"""Measured legacy omissions stay explicit, read-only and bound to review."""
import os
import socket
import stat
import unittest

from sv08_export import ExportAdapter, OMITTED_SOCKETS, legacy_omissions
from sv08_recovery_links import validate_modes
import test_recovery_links as fixture


class LegacyPolicyTests(unittest.TestCase):
    def nodes(self):
        def stamp(mode, size=0, uid=0, links=1):
            return (1, 2, mode, size, 3, 4, uid, 999, links)
        h = ('sv08','admin-image-jobs')
        return {('sv08',):stamp(stat.S_IFDIR|0o700),
                ('sv08','state.json'):stamp(stat.S_IFREG|0o600),
                h:stamp(stat.S_IFDIR|0o700),
                (*h,'ledger.lock'):stamp(stat.S_IFREG|0o600),
                (*h,'worker.lock'):stamp(stat.S_IFREG|0o600)}
    def test_exact_lock_only_tree_and_all_metadata_refusals(self):
        nodes=self.nodes(); h=('sv08','admin-image-jobs')
        self.assertEqual(legacy_omissions(list(nodes.items())), {h,(*h,'ledger.lock'),(*h,'worker.lock')})
        for path, index, value in [(h,2,stat.S_IFDIR|0o755),((*h,'ledger.lock'),3,1),
                                   ((*h,'worker.lock'),6,1000),((*h,'ledger.lock'),8,2),
                                   (('sv08','state.json'),2,stat.S_IFLNK|0o777)]:
            altered=dict(nodes); stamp=list(altered[path]); stamp[index]=value; altered[path]=tuple(stamp)
            with self.subTest(path=path,index=index),self.assertRaises(ValueError):legacy_omissions(list(altered.items()))
        for name in ('debris','history-format-v2.lock','job-123.json'):
            altered={**nodes,(*h,name):nodes[(*h,'worker.lock')]}
            with self.subTest(name=name),self.assertRaises(ValueError):legacy_omissions(list(altered.items()))
    def test_terminal_links_require_exact_target_owner_and_socket(self):
        socket_path=next(iter(OMITTED_SOCKETS)); path=(*socket_path[:-1], 'gcode.tty')
        base=self.nodes(); base[socket_path]=(1,2,stat.S_IFSOCK|0o755,0,3,4,0,0,1)
        base[path]=(1,3,stat.S_IFLNK|0o777,10,3,4,0,0,1,'/dev/pts/0')
        self.assertIn(path,legacy_omissions(list(base.items())))
        for index,value in [(6,1000),(9,'/dev/pts/1'),(9,'../../etc/passwd')]:
            altered=dict(base);stamp=list(base[path]);stamp[index]=value;altered[path]=tuple(stamp)
            with self.subTest(index=index,value=value),self.assertRaises(ValueError):legacy_omissions(list(altered.items()))
        altered=dict(base);del altered[socket_path]
        with self.assertRaises(ValueError):legacy_omissions(list(altered.items()))
        base[path]=(1,3,stat.S_IFREG|0o600,10,3,4,0,0,1)
        self.assertNotIn(path,legacy_omissions(list(base.items())))
    def test_health_modes_require_root_state_and_matching_journal(self):
        root=('data','sv08'); journal=(*root,'shared','logs','journal')
        entries={p:dict(type='directory',mode=0o755,uid=0,gid=77) for p in
                 [('data',),root,(*root,'shared'),(*root,'shared','logs'),journal]}
        entries[journal]['mode']=0o2755
        entries[(*root,'state.json')]=dict(type='file',mode=0o600,uid=0,gid=0)
        child=(*journal,'boot-health'); entries[child]=dict(type='directory',mode=0o2700,uid=0,gid=77)
        validate_modes(entries)
        for path,key,value in [(child,'gid',78),(child,'mode',0o2755),(journal,'mode',0o755),(root,'uid',1000)]:
            altered={p:dict(v) for p,v in entries.items()};altered[path][key]=value
            with self.subTest(path=path,key=key),self.assertRaises(ValueError):validate_modes(altered)
        with self.assertRaises(ValueError):validate_modes(entries,1)


class LegacyExportTests(unittest.TestCase):
    setUp = fixture.RecoveryLinksTests.setUp
    export = fixture.RecoveryLinksTests.export
    restorer = fixture.RecoveryLinksTests.restorer
    @unittest.skipUnless(os.geteuid()==0, 'coordinator root fixture replay')
    def test_combined_measured_layout_roundtrip_and_change_detection(self):
        self.exporter.legacy_migration=True
        self.exporter.targets['usb']['label']='Test USB'
        h=self.source/'sv08/admin-image-jobs';h.mkdir(mode=0o700)
        for name in ('ledger.lock','worker.lock'):(h/name).touch(mode=0o600)
        sockets=[]
        for relative in OMITTED_SOCKETS:
            directory=self.source.joinpath(*relative[:-1]);directory.mkdir()
            connection=socket.socket(socket.AF_UNIX)
            fd=os.open(directory,os.O_RDONLY|os.O_DIRECTORY)
            try: connection.bind(f'/proc/self/fd/{fd}/api.sock')
            finally: os.close(fd)
            sockets.append(connection)
            self.addCleanup(connection.close)
            (directory/'gcode.tty').symlink_to('/dev/pts/0')
        journal=self.source/'sv08/shared/logs/journal';journal.mkdir();journal.chmod(0o2755)
        os.chown(journal,0,999)
        for name in ('boot-health','commissioning-health'):
            child=journal/name;child.mkdir();os.chown(child,0,999);child.chmod(0o2700)
        plan=self.exporter.prepare('usb'); summary=ExportAdapter(self.exporter).summary(plan)
        self.assertEqual(summary['omitted_temporary_links'],2)
        self.assertTrue(summary['omitted_lock_only_history'])
        self.assertEqual(summary['entries'],len(plan['entries'])-7)
        archive=self.export();restore=self.restorer(archive);restore.execute(restore.prepare('target','backup'))
        restored=self.parent/'restored/sv08'
        self.assertFalse((restored/'admin-image-jobs').exists())
        self.assertEqual(stat.S_IMODE((restored/'shared/logs/journal/boot-health').stat().st_mode),0o2700)
        self.assertFalse(list(restored.glob('sensor-*/gcode.tty')))
        (h/'worker.lock').write_bytes(b'changed')
        with self.assertRaises(ValueError):self.exporter.execute(plan)
        self.exporter.legacy_migration=False
        with self.assertRaises(ValueError):self.exporter.prepare('usb')
