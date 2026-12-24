from test_data_budget import fixture_budget, fixture_root
from contextlib import contextmanager
import hashlib
import io
import json
import os
from pathlib import Path
import sqlite3
import sys
import tarfile
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'runtime'))
from sv08_export import Export, ExportAdapter, publish
from sv08_recovery import RecoveryController
from sv08_state import Store


class ExportTests(unittest.TestCase):
    def setUp(self):
        temporary=tempfile.TemporaryDirectory(dir=fixture_root());self.addCleanup(temporary.cleanup)
        self.root=Path(temporary.name);self.source=self.root/'source';self.source.mkdir()
        self.target=self.root/'usb';self.target.mkdir()
        (self.source/'state.json').write_text('damaged registry')
        (self.source/'config').mkdir();(self.source/'config/printer.cfg').write_text('private configuration')
        self.depth=0
        @contextmanager
        def admission(target):
            self.assertEqual(target,'usb-1');self.assertEqual(self.depth,0)
            self.depth+=1
            try:yield
            finally:self.depth-=1
        self.export=Export(self.source,{'usb-1':{'path':self.target,'label':'Test USB'}},admission,reserve_bytes=0)

    def test_historical_sockets_are_bound_but_not_archived(self):
        import socket
        from sv08_export import inventory
        def bind_socket(path):
            # Keep AF_UNIX names short even in long CI fixture directories.
            fd = os.open(path.parent, os.O_DIRECTORY)
            try:
                with socket.socket(socket.AF_UNIX) as endpoint:
                    endpoint.bind(f'/proc/self/fd/{fd}/{path.name}')
            finally:
                os.close(fd)

        endpoints=[]
        for directory in ('sensor-observation-20261004', 'sensor-observation-20261004-f2'):
            path=self.source/'sv08'/directory/'api.sock'
            path.parent.mkdir(parents=True)
            bind_socket(path)
            endpoints.append(path)
        plan=self.export.prepare('usb-1')
        controller=RecoveryController(Store(self.source, budget=fixture_budget()),ExportAdapter(self.export))
        review=controller.plan('recovery.export',{'destination':'usb-1'})
        self.assertEqual(review['export']['omitted_sockets'],2)
        self.assertEqual(review['export']['entries'],len(plan['entries'])-2)
        self.assertIn('connections skipped (2)',review['effect'])
        self.assertEqual(list(self.target.iterdir()),[])
        with self.assertRaisesRegex(ValueError,'too many entries'):
            inventory(self.source,limit=len(plan['entries'])-1)
        result=self.export.execute(plan)
        with tarfile.open(self.target/result['filename']) as archive:
            self.assertFalse(any(name.endswith('api.sock') for name in archive.getnames()))
            self.assertEqual(archive.extractfile('data/state.json').read(),b'damaged registry')
        from sv08_export import HashWriter
        original=HashWriter.write
        changed=False
        def remove_socket(writer, block):
            nonlocal changed
            if not changed:
                endpoints[0].unlink();changed=True
            return original(writer, block)
        with patch.object(HashWriter, 'write', remove_socket):
            with self.assertRaisesRegex(ValueError,'Source changed during export'):
                self.export.execute(plan)
        self.assertEqual(len(list(self.target.iterdir())),1)
        endpoints[0].write_text('ordinary payload')
        with self.assertRaisesRegex(ValueError,'changed'):
            self.export.execute(plan)
        plan=self.export.prepare('usb-1')
        result=self.export.execute(plan)
        with tarfile.open(self.target/result['filename']) as archive:
            self.assertEqual(archive.extractfile('data/'+str(endpoints[0].relative_to(self.source))).read(),b'ordinary payload')
        unrelated=self.source/'unrelated.sock'
        bind_socket(unrelated)
        with self.assertRaisesRegex(ValueError,'special files'):
            self.export.prepare('usb-1')
        unrelated.unlink()
        endpoints[1].unlink();os.mkfifo(endpoints[1])
        with self.assertRaisesRegex(ValueError,'special files'):
            self.export.prepare('usb-1')

    def test_special_modes_refuse_before_archive_publication(self):
        file=self.source/'config/printer.cfg'
        for mode in (0o2755,0o4755,0o1755):
            file.chmod(mode)
            with self.subTest(mode=mode),self.assertRaisesRegex(ValueError,'permission metadata'):
                self.export.prepare('usb-1')
            self.assertEqual(list(self.target.iterdir()),[])
        file.chmod(0o644)
        journal=self.source/'shared/logs/journal';journal.mkdir(parents=True);journal.chmod(0o2755)
        # Even a matching path/mode needs real state ancestry and root ownership.
        (self.source/'state.json').unlink()
        with self.assertRaisesRegex(ValueError,'permission metadata'):self.export.prepare('usb-1')
        self.assertEqual(list(self.target.iterdir()),[])

    def test_real_archive_readback_and_corrupt_registry_preserved(self):
        before={str(p.relative_to(self.source)):p.read_bytes() for p in self.source.rglob('*') if p.is_file()}
        plan=self.export.prepare('usb-1');self.assertEqual(list(self.target.iterdir()),[])
        result=self.export.execute(plan)
        path=self.target/result['filename']
        self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(),result['sha256'])
        with tarfile.open(path) as archive:
            self.assertEqual(archive.extractfile('data/state.json').read(),b'damaged registry')
            self.assertEqual(archive.extractfile('data/config/printer.cfg').read(),b'private configuration')
            manifest=json.load(archive.extractfile('export-manifest.json'))
            self.assertEqual(len(manifest['files']),2)
        self.assertEqual(before,{str(p.relative_to(self.source)):p.read_bytes() for p in self.source.rglob('*') if p.is_file()})
        self.assertEqual(self.depth,0)

    def test_controller_review_and_apply_creates_a_real_archive(self):
        controller=RecoveryController(Store(self.source, budget=fixture_budget()),ExportAdapter(self.export))
        self.assertTrue(controller.status()['capabilities']['recovery.export']['available'])
        plan=controller.plan('recovery.export',{'destination':'usb-1'})
        self.assertIn('private configuration',plan['effect'])
        self.assertNotIn('connections skipped',plan['effect'])
        self.assertEqual(plan['export']['label'],'Test USB')
        self.assertEqual(list(self.target.iterdir()),[])
        result=controller.apply(plan)
        self.assertTrue((self.target/result['filename']).is_file())
        with self.assertRaises(ValueError):controller.plan('recovery.boot',{'slot':'A'})

    def test_no_replace_publication_preserves_existing_output(self):
        (self.target/'partial').write_bytes(b'new')
        (self.target/'existing').write_bytes(b'keep')
        fd=os.open(self.target,os.O_RDONLY|os.O_DIRECTORY)
        try:
            with self.assertRaises(FileExistsError):publish(fd,'partial','existing')
        finally:os.close(fd)
        self.assertEqual((self.target/'existing').read_bytes(),b'keep')

    def test_preexisting_partial_is_not_removed_after_creation_collision(self):
        existing=self.target/'.sv08-user-data-collision.tar.partial'
        existing.write_bytes(b'previous interrupted export')
        plan=self.export.prepare('usb-1')
        with patch('sv08_export.uuid.uuid4',return_value=SimpleNamespace(hex='collision')):
            with self.assertRaises(FileExistsError):self.export.execute(plan)
        self.assertEqual(existing.read_bytes(),b'previous interrupted export')

    def test_source_change_and_destination_replacement_refused(self):
        plan=self.export.prepare('usb-1');(self.source/'state.json').write_text('changed')
        with self.assertRaisesRegex(ValueError,'changed'):self.export.execute(plan)
        plan=self.export.prepare('usb-1');self.target.rename(self.root/'previous-usb');self.target.mkdir()
        with self.assertRaisesRegex(ValueError,'changed'):self.export.execute(plan)
        self.assertEqual(list(self.target.iterdir()),[])

    def test_links_special_files_and_overlapping_destination_refused(self):
        for make in (lambda p:p.symlink_to('/etc/passwd'),lambda p:os.mkfifo(p)):
            path=self.source/'unsupported';make(path)
            with self.assertRaises(ValueError):self.export.prepare('usb-1')
            path.unlink()
        self.export.targets['usb-1']['path']=self.source/'export'
        with self.assertRaisesRegex(ValueError,'overlap'):self.export.prepare('usb-1')

    def test_short_space_and_size_limit_refused_before_writing(self):
        fs=SimpleNamespace(f_bavail=0,f_frsize=4096,f_bsize=4096,f_favail=1000,f_files=1000)
        with patch('sv08_export.os.fstatvfs',return_value=fs):
            with self.assertRaisesRegex(ValueError,'space'):self.export.prepare('usb-1')
        self.export.max_archive_bytes=10240
        with self.assertRaisesRegex(ValueError,'file-size'):self.export.prepare('usb-1')
        self.assertEqual(list(self.target.iterdir()),[])

    def test_readback_failure_never_publishes_complete_archive(self):
        plan=self.export.prepare('usb-1')
        with patch('sv08_export.verify_archive',side_effect=ValueError('readback failed')):
            with self.assertRaisesRegex(ValueError,'readback'):self.export.execute(plan)
        self.assertEqual(list(self.target.iterdir()),[])
        self.assertEqual(self.depth,0)

    def test_partial_path_replacement_never_publishes_replacement_inode(self):
        plan=self.export.prepare('usb-1')
        import sv08_export
        original=sv08_export.verify_archive
        def replace_after_readback(path, expected, size, checksum, header_bytes):
            result=original(path, expected, size, checksum, header_bytes)
            partial=self.target/'.sv08-user-data-race.tar.partial'
            partial.rename(self.target/'detached-partial')
            partial.mkdir()
            return result
        with (patch('sv08_export.uuid.uuid4',return_value=SimpleNamespace(hex='race')),
              patch('sv08_export.verify_archive',side_effect=replace_after_readback)):
            with self.assertRaisesRegex(ValueError,'partial changed'):
                self.export.execute(plan)
        self.assertTrue((self.target/'detached-partial').is_file())
        self.assertTrue((self.target/'.sv08-user-data-race.tar.partial').is_dir())
        self.assertEqual(list(self.target.glob('*.tar')),[])

    def test_admission_fingerprint_and_final_rechecks_prevent_publication(self):
        class Guard:
            fingerprint='reviewed-media'
            checks=0
            fail_at=None
            def recheck(self):
                self.checks+=1
                if self.checks==self.fail_at:raise ValueError('medium changed')
        guard=Guard()
        @contextmanager
        def admission(_):
            self.depth+=1
            try:yield guard
            finally:self.depth-=1
        self.export.admission=admission
        plan=self.export.prepare('usb-1')
        guard.fingerprint='replacement'
        with self.assertRaisesRegex(ValueError,'media changed'):self.export.execute(plan)
        guard.fingerprint='reviewed-media'
        # Rechecks before writing, before publication, and after directory fsync.
        for failure in (1,2,3):
            guard.checks=0;guard.fail_at=failure
            with self.assertRaisesRegex(ValueError,'medium changed'):self.export.execute(plan)
            self.assertEqual(list(self.target.iterdir()),[])
            self.assertEqual(self.depth,0)

    def test_source_mutation_during_copy_never_publishes(self):
        from sv08_export import HashReader
        plan=self.export.prepare('usb-1');original=HashReader.read
        def changed(reader,size):
            data=original(reader,size)
            (self.source/'state.json').write_text('changed while copying')
            return data
        with patch.object(HashReader,'read',changed):
            with self.assertRaisesRegex(ValueError,'changed'):self.export.execute(plan)
        self.assertEqual(list(self.target.iterdir()),[])

    def test_fat_without_inode_accounting_and_counted_inode_exhaustion(self):
        available=SimpleNamespace(f_bavail=100000,f_frsize=4096,f_bsize=4096,f_favail=0,f_files=0)
        with patch('sv08_export.os.fstatvfs',return_value=available):self.export.prepare('usb-1')
        available.f_files=100000
        with patch('sv08_export.os.fstatvfs',return_value=available):
            with self.assertRaisesRegex(ValueError,'inodes'):self.export.prepare('usb-1')

    def test_sparse_file_expansion_and_long_unicode_paths_are_budgeted(self):
        path=self.source/('é'*80);path.mkdir()
        with (path/'sparse').open('wb') as stream:stream.truncate(1024*1024)
        plan=self.export.prepare('usb-1');result=self.export.execute(plan)
        self.assertLessEqual((self.target/result['filename']).stat().st_size,plan['required_bytes'])

    def test_snapshot_keeps_sqlite_database_and_committed_wal(self):
        path=self.source/'database.sqlite'
        with sqlite3.connect(path) as connection:
            connection.execute('PRAGMA journal_mode=WAL');connection.execute('create table t(value)')
            connection.execute("insert into t values ('preserved')");connection.commit()
            result=self.export.execute(self.export.prepare('usb-1'))
            # Restore only these fixed names into a disposable test directory.
            restore=self.root/'restored';restore.mkdir()
            with tarfile.open(self.target/result['filename']) as archive:
                for name in ('database.sqlite','database.sqlite-wal'):
                    (restore/name).write_bytes(archive.extractfile('data/'+name).read())
            with sqlite3.connect(restore/'database.sqlite') as recovered:
                self.assertEqual(recovered.execute('select value from t').fetchone(),('preserved',))
