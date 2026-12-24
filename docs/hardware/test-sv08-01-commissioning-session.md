# One SV08 commissioning session

Status: prepared offline; no physical check is marked passed here. This is the
single H01/H02/H04/H05/H06 session form linked by the
[human queue](coordinated-human-tasks.md). Use it for the identified printer with its actual selected definitions, including modifications. The filename retains its historical named
machine identity; an unmodified printer and exhaustive parameter combinations are not prerequisites for this session.
See the [current readiness and remaining gaps](../development/stock-printer-readiness.md).

The purpose is to reach an attended first print with the correct configuration,
without asking for repeated inspections, media moves or calibration transcription.
Keep one private session record and link it from every consuming H row. Do not put
serials, private configuration, calibration, keys or raw captures in this document.

## Current candidate bindings — 2026-11-17

Superseding preparation note: the new blank SC16G SD is identified read-only on
Beelink and remains unwritten. Passive actual-printer inventory exposed protected
eMMC boot regions missing from the reader. The correction at `7317a89` passes
source checks and its in-memory reader now succeeds on the actual eMMC, without
deployment or mutation. [Evidence](https://github.com/drew442/sv08-mainline/blob/bc1c71a39301630779892c505203ef4caa0d910b/docs/features/supported-release-candidate/boot-area-evidence.json).
The DD65 image/bundle bindings below remain historical, superseded and **not for
deployment**. Current independent-SD policy waits for a separate USB backup disk;
then refresh affected artifacts from cached pinned inputs. Source self-validation
is recorded at `bc1c71a`; no physical H acceptance is claimed. At that source checkpoint, ceilings were source 7,200 seconds/1 GiB and native
18,000 seconds/124 GiB; conservative charges were 3,900 seconds/880 MiB and
12,100 seconds/98 GiB, without deletion credits. The current continuation below
supersedes those preparation figures.


### Current native refresh at 7317a89

This continuation supersedes the DD65 artifact bindings below. It changes no
production source beyond the already validated protected-boot-area repair;
production paths at `7317a890b4cf812f2010c3fdf480edb0657e8d8b` match PR39 head
`5cd49102f83b512f210c868df925934c44309a11`. No image was installed or printer
service/output operated. The separate USB backup drive remains unidentified.

| Artifact | Bytes | SHA256 |
| --- | ---: | --- |
| Normal revision 4 disk | 7818182656 | `f8eaeac00354895b4bfdab9274cd68ddb1a35d65c683748610220752d5efc61a` |
| Internal recovery | 536870912 | `ea326e623141fd7cee2a8e58f17fbd4619eb12fd1df6192838f42b41e9f2500a` |
| Signed revision 5 OTA | 545114542 | `096369b715fd26a91b019f6519b40280ec4385d73ea2ab9c90acbe1f90052883` |

The refreshed normal root passed clean-owner/identity/disabled-physical-service
checks and preserved its DD65 source parent before retirement. Fresh recovery
assembly used the cached 285 pinned packages and unchanged owner supplement;
board derivations preserved the base. Internal recovery and SD root derivation
pass. All six normal filesystems, partition byte readbacks, SPL and both boot
environment copies pass. The default **selected-software** gate checked matching
anonymous public source in all three actual software roots, both normal roots'
application bindings and selected notices. This is construction/source evidence,
not physical boot, legal completeness, whole-image reproducibility or a printing
release. The gate retains those explicit limits.

The revision 5 bundle's signer is trusted by the qualification CA. Both payload
streams match their signed image hashes and its embedded release/source/MCU
recommendation matches. Inspection left its source root unchanged, with bytecode
writes explicitly disabled. Actual verity-device installation, production health
and the revision 4→5 trial/reboot journey remain unproven. This bundle does not
authorise updating the current legacy installation directly. Normal-image
filesystem IDs were probed read-only at their verified GPT extents for the later
post-install recovery policy; they are artifact facts, not a claim about the
currently installed target.

<details>
<summary>Source-bound commands, receipts and carried allowance</summary>

| Phase (existing builders; exact invocation in private receipt) | Exit | Elapsed seconds | Log SHA256 |
| --- | ---: | ---: | --- |
| recovery / assemble | 0 | 210.102 | `e57e446aac57fb3bd0d11135a6aab34cb422136256334bf78c6af33a1354ca7f` |
| recovery / derive-emmc | 0 | 35.254 | `b3b47c2e059ce6bca5723da62b9bf9872fd4a0ddea54be64c4474efa472c3224` |
| recovery / build-emmc | 0 | 221.695 | `3694be4f58b6032263e9805f3fd10fe8f7bf13a3aa716afd84405304a40ede02` |
| recovery / derive-sd | 0 | 36.838 | `a977716e7cb5a03569bff4a7aa6b0f777882951fba1611a0d43212efe2378567` |
| normal / compose | 0 | 117.271 | `ae0da34795b9df9c99ee38384a4f39da30bb28d4d9a3bc663b4bbc8c41f905d8` |
| normal / readback | 0 | 31.856 | `c7a9e8ccd6ba5dcc3f6545c11744164b9dc7c0432e94ccd960c9d0a7c26b6acb` |
| normal / selected-software | 0 | 215.863 | `ab85d53eb31a77603ff6a3f757fde6ae434924cdcdb7061635cc96199cbe24a3` |
| update / prepare-update-root-7317a89.py | 0 | 42.752 | `bb78ae359691cfc084d2938ff4397760dc8e61dfe7cd9e785f775f1a90acaffa` |
| update / build-update-payloads-7317a89.py | 0 | 20.561 | `ffb5b0b7dfad1b89c240b40013c4435db09805f62e30fe809b9a564b3a68dbab` |
| update / sign-update-7317a89.py | 0 | 165.826 | `67a4c64b86a99508e62ff2acae4d6ea7a0cf3ecc8a56587037ad654a6cc47e8d` |
| update / readback-update-7317a89.py | 0 | 6.825 | `5b4c71edf5f044923e6cf367e7071138c017fc39b7a51729b8e0eed3770bbf22` |

Coordinator additionally refreshed/staged/finalized the normal cached root in
44.725 seconds. Existing product commands are `recovery_image.py`
assemble/derive/build, `assemble_supported_candidate.py`, the default
`prepare_release.py` selected-software gate, RAUC bundle/trusted inspection and
read-only stream/partition comparisons. No OS bootstrap or permanent host change.
The small scripts and complete phase commands/logs remain in the assigned private
release workspace and Codex `~/.sv08-release-20261117/`; failed default-SFTP intake
was retained and corrected to the existing legacy SCP transport before building.

Exact aggregate receipt: `/run/a733-guests/sv08-release-20261117/logs/artifact-refresh-7317a89.json`,
SHA256 `fc2167f07f144f5d8ea92405be35b6347295f04c36ec379eb7a8e27c90165973`; its copy is
`~/.sv08-release-20261117/boot-area-fix/artifact-refresh-7317a89.json`. It pins the
normal finalization/parent/owner, recovery assembly/build, composition, signed
bundle/readback and release report/manifest receipts. Filesystem observations are
in adjacent `normal-7317a89-filesystems.json`. Full image and bundle stay private
in `workspace/candidate/build/supported-emmc-7317a89/` and `update5-7317a89/out/`.

Current allocation supersedes earlier preparation figures only: source ceiling
7,200 process-seconds/1 GiB; conservative source charge 4,000 seconds/896 MiB.
Native ceiling remains 18,000 process-seconds, with a bounded additional 4 GiB
output continuation to **128 GiB** for mandatory refresh/temporary output and the
pending SD artifact. Conservative native charge is now **14,500 seconds/126 GiB**.
The existing 32 GiB workspace is included, previous attempts carry forward and
deletion earns no credit. The last direct size observation accounts for
25,370,057,849 new logical bytes, including retired current components; the
conservative charge also covers temporary generation. Native
`logs/native-refresh-allowance.json` and `native-refresh-output-continuation.json`
retain the unchanged scope/authority and earlier ceilings. These are continuations
of the same release goal, not new physical-operation permission.

After byte checks, redundant current partition/OTA components, obsolete DD65 roots
and superseded OTA bundles were retired. Their JSON receipts/hashes and the two
round-trip-verified prototype archives remain. Current full disk, signed bundle,
current normal/update/recovery roots, package/app/kernel/license caches and native
fixture remain. Workspace free space after retirement: **14,026,801,152 bytes**.
No SD/eMMC write, target service restart, MCU operation or public binary release
occurred. Source-checkpoint hashes/records remain at their original revisions.

</details>

Next action: identify the separate USB drive and its host/location, then bind the
export/restore inventories to the actual SD/backup/eMMC, finish the SD build and
script-bound loader, and obtain the existing exact-operation assessment/authority.
Preserve the tested rescue SD. All physical commissioning/printing/peripheral and
candidate-specific update/recovery acceptance remains in the existing H phases.

### Preserved pre-refresh bindings

Preparation only; no physical launch/write is authorised. These historical bindings belong to
[PR39](https://github.com/drew442/sv08-mainline/pull/39), whose source checks and
four hosted workflows passed. The source feature remains self-validated, awaiting
integration; the full release goal remains active. Keep the source worktree and
native build checkout frozen rather than rebuilding for this coordinator record.

<details>
<summary>Coordinator bindings, offline checks and cumulative allowance</summary>

| Item | Prepared binding / remaining condition |
| --- | --- |
| Fitted hardware | Owner confirmed saved revision 13: Funssor/CN3D heated bed, factory mainboard/toolhead/hotend, filament sensor and exhaust fan. This declaration does not close wiring, input association, MCU identity or thermal checks. |
| Production source | `dd65c33f51d535c1f9f3ff7a15482fc5bb4c008d`; pinned host Klipper `f0892d82b0f1c1228454f09eb508eddde2250f4b`. Source/evidence candidate `adb8be0d061bd4eac3fc8623ea86a600e4248f13`; PR head `9e874f075e4a2332aa97aee52c4301f26fbfb138`. Later queue/packet records do not change the built production inputs. |
| Initial normal disk | `0.1.0-supported-candidate.1`, revision 4, 7,818,182,656 bytes; SHA256 `49697c8eaf21f9b8d83784d3e3525aed3f2bdec38f1a707cdb83647e1362ec63`. Six filesystems/partition readbacks, loader and both environment copies checked; actual normal boot remains unqualified. |
| Update qualification payload | `0.1.0-supported-candidate.2`, revision 5, 545,122,734 bytes; SHA256 `dba542811057ff68df1cf899aa29b4178ee06a36a58ef7abfa2d995d42c0d019`. Signer, payload hashes and embedded release identity checked. This is the later revision 4→5 trial payload, not authority or proven eligibility to update the current legacy installation. |
| Recovery / media | Current internal recovery and independent-SD source base are built. **No current independent-SD artifact/admission profile is ready:** spare SD and backup drive identities/location are still required. Preserve the tested rescue SD. Initial migration is planned through independent-SD installation/private-data restore/owner enrollment, subject to exact-operation review. |
| Saved configuration | Private saved-hardware capture SHA256 `1e4ddf2ef152bc1f6c4b6012f679d4bb613d3ba61b7cdc4a71ee7c6626831cc6`; generated preview JSON `21161db468d2d029ea8604f93d99788359525bd440a4bfa0821962c04feb7115`. The preview is complete with printing disabled; it is not an applied/active publication receipt. Regenerate/review after restore against the installed release and record that receipt before normal commissioning permission. |
| Input-only phase | Private 1,203-byte candidate SHA256 `af010cc9e3c8a3e992dfe6f28300ea0101b655f1d25dd8d8e6beda57bab9a154`, derived from that captured selection. It contains only the two MCU declarations, inert `kinematics: none`, exact selected thermistor curves/conversion settings, temperature inputs and empty probe/filament button handlers. No heaters, motors, fans, includes, actuation macros or nonempty event commands. |
| Stop / phase activation | Still requires exact live launch/socket ownership, lifetime/stop procedure, target/boot-state binding, independent operation assessment and owner authority. The input-only artifact is not a substitute managed Full publication and must not be fed to the normal commissioning service or used to remove its guards. No generic unmask/start or readiness-marker creation is approved. |

The input-only candidate reached **ready** using the actual pinned production
validator in native ARM64/KVM, with observed 8-second CPU/256 MiB address-space
limits and unchanged 10-second readiness deadline. `query-kvm` reported enabled
and present; guest boot ID `760a5a3e-fe3f-437d-b25e-91340834f431` exited 0 and stopped.
The source helper hash is `77fe141910f601962a67efc5d225a5115d49887e6923e73d3b35aca3193b4c3e`;
the returned dictionary hash is `86665c7ba90587f09347af0001faf3681cc35819141b5c37c1f646e49a15125b`.
This establishes parser/software readiness only, using file-output simulated MCUs;
it does not connect to actual MCUs, establish firmware compatibility, prove
physical sensor associations/accuracy or approve a physical launch. A first local
derivation guard stopped before output because it assumed a generic sensor name;
the corrected candidate preserves the exact two named thermistor definitions
already selected by the owner. No default conversion was substituted.

Private assigned evidence: `~/.sv08-release-20261117/commissioning/` on Codex
(`inputs.cfg`, provenance, original failed derivation, allowance, native summary,
filtered runtime limits and `packet-evidence.json`). Native raw diagnostics remain
under `/run/a733-guests/sv08-release-20261117/logs/native-input-stage/` on the ARM
runner. Native summary SHA256 `5d236ae4e62eabb13274544ef5179acca40c87efe39caded7b827006de8bcd56`;
filtered runtime receipt SHA256 `f3b4f73d8beb4ac5f10a617b3951c0e4fa6310c171d5f5df81a060c7eb3de326`. Keep private serials/configuration
out of this public form. [Built artifact receipts](https://github.com/drew442/sv08-mainline/blob/adb8be0d061bd4eac3fc8623ea86a600e4248f13/docs/features/supported-release-candidate/candidate-build-evidence.json)
retain the construction/source/notice evidence and its precise limits.

At `2026-11-17T11:53:41+00:00`, a read-only metadata snapshot of the identified installed eMMC data
partition matched the build profile's expected medium identity. It reported
1,929,543,680 available bytes, 156,223 available inodes and 504,561,664 allocated
bytes under `/data/sv08`; no private file contents were read by that snapshot and
no service/configuration/output change was requested. Receipt SHA256
`9b862c4a3e77f6ad9034194eee86f60f7224ab5bf167bd7482274781f71c224f`. The current guard calculation admits the actual
545,122,734-byte bundle plus an assumed maximum 256 MiB state copy: required
1,625,419,776 bytes/8,256 inodes. A hypothetical 1 GiB bundle plus that copy correctly
refuses. These are calculations against the older installed filesystem snapshot,
not an allocation or new-candidate/restore measurement; recheck immediately before
any live operation. Do not delete user data to turn a refusal into a pass.

This preparation retained prior consumption/attempts and used the existing source
and native allowances: conservative cumulative upper bounds are 3,620 process-seconds/
708 MiB source and 11,360 seconds/(93 GiB+64 MiB) native, within 7,200 seconds/1 GiB and
14,400 seconds/96 GiB respectively. The logical 32 GiB workspace remains charged, the
existing native fixture was reused, and no image was rebuilt or deletion credit
claimed. Media identification and physical gates remain unmet.


</details>

## Before scheduling the attended work

The coordinator prepares the exact candidate/configuration manifest, firmware/source
matches, last applicable evidence, logging and a known stop/restore route. The owner
confirms the actual target and available independent recovery medium. Reuse earlier
measurements only when the same parts, wiring and configuration still match; do not
ask the owner to recreate source inventories. Never ask for a media move before
reviewed bytes, target boundaries and the writing procedure are ready.

The session packet must identify how Klipper will be launched for each approved
phase, its configuration hash, service/socket ownership, output limits and stop
procedure. Configuration publication deliberately leaves Klipper stopped. Current
diagnostic images retain production masks and do not grant normal OS-health
readiness. Their physical commissioning launch must receive a separate exact-target
operation assessment and owner authorization. **No generic unmask/start command or
fabricated health marker is part of this form.** If no supported/reviewed activation
route is ready, stop at that explicit integration dependency before requesting
output tests; do not disguise it as a failed sensor or ask the owner to debug Linux.

For an unqualified factory host, prepare target-specific boot/MCU and independent
recovery checks before any installation. The existing complete diagnostic image is
not a generic stock printing installer. This session does not authorize flashing,
power cycling, motion or heating merely because its instructions exist.

## One header, one result log

Record these once in the assigned private session directory:

- Date/operator, physical target, selected profile and fitted parts; mark stock or modified.
- Image/source/slot/boot and both MCU revision/identity bindings; reuse exact known evidence where still applicable.
- Saved hardware revision and final Full configuration/manifest hash/publication receipt; record each earlier input-only, setup or calibration candidate separately.
- Independent reference instrument, approved phase limits, stop control, recovery route and capture paths.
- Exact reviewed activation procedure, operation authorization and coordinator contact.

Use a single row per phase: `time | configuration hash / launch-stop review binding | pass/fail/inconclusive | observation/evidence | next action`.
A failed/inconclusive prerequisite stops dependent phases. Leave later rows unpassed.
A safe pause between phases is allowed; changed hardware/configuration invalidates
its dependent evidence, not unrelated completed checks.

## The session, in order

| Phase | Owner/coordinator action and observable pass condition | H dependency |
| --- | --- | --- |
| 1. Identify the fitted machine | With power isolated, including USB/serial back-power, confirm board/connector/part evidence and wiring changes without unnecessary disassembly. Confirm factory bed/hotend/sensors or choose definitions for the actual replacements. Do not select a factory sensor merely because a hotend name matches. | H01 |
| 2. Establish the host and stopped setup | Arm capture, then use only the reviewed boot/installation procedure. Confirm intended slot, persistent configuration/identity, correct MCU revision/serial association, Mainsail/Moonraker access and no unintended outputs. Confirm the independent recovery/stop route. No trial, update or service race may be active. | H02/H04 |
| 3. Check inputs before outputs | Use the reviewed input-only configuration. Observe each actual probe/filament/endstop released–operated–released transition and physical association. Compare plausible stable ambient readings with the independent reference. Take pins, names and configured conversion settings from this session's generated manifest, not old hardcoded pin tables. | H05 |
| 4. Verify stop, fans and motors | After phase 3 and exact action review, enable only the approved phase. Verify the stop path and each physically identified fan; check one bounded motor action/direction at a time with clear travel. Wrong direction, unexpected motion or inability to stop is a failure. | H06 |
| 5. Establish homing/probing | Verify the configured probe and sensorless/DIAG dependencies before the separately reviewed bounded homing sequence. Do not issue ordinary `G28`, gantry levelling or mesh before these dependencies pass. Keep pressure GPIO observations separate from proprietary automatic calibration. | H06 |
| 6. Validate heating and extrusion | With identified sensor/heater parts, reviewed limits and an independent reference, observe each approved controlled heat response and shutdown. Stop on implausible readings, overshoot or protection failure. Perform reviewed PID/extrusion checks only after thermal behavior is accepted; persist any measured gains with native `SAVE_CONFIG` as described below, never by borrowing factory measured gains. Maximum configuration limits are not initial test targets. | H06 |
| 7. Record manual probe calibration | Establish the reviewed gantry/bed plane at the intended thermal state, then run the supported manual probe procedure and native `SAVE_CONFIG`. Wait for restart and automatic reconciliation, then confirm the persisted value in Cockpit. Exercise the actual print-start levelling and Z-rehoming sequence and verify the nozzle-to-bed reference before first extrusion. If levelling changes that reference, recalibrate after levelling and rebuild the mesh before printing. | H06 |
| 8. First layer and print controls | With all preceding gates passed, use a known bounded test file and matching slicer start/end controls. Attend the first layer; separately verify pause, resume, cancel and shutdown. Record observed behavior, not just a successfully uploaded file. | H06 |
| 9. Finish cleanly | Stop the job and outputs, preserve logs/calibration/configuration, confirm the intended persistent/stopped service state and record which capabilities are accepted. Accept the actual configured printer and record its selected definitions; no exhaustive combination testing is required. | H02/H06 closure |

Stop immediately for smoke, unexpected heat/motion, wrong input association,
communication loss or any inability to stop. Use the reviewed independent stop
control. Do not continue by weakening heater protections, inventing offsets,
changing limits or disabling a guard. Send one exact failed phase/evidence reference
to the coordinator and keep the setup available for diagnosis where safe.

Fine sensor-curve fitting remains deferred. The earlier chamber BLE measurement is
a location-specific ambient reference, not proof of heater temperature accuracy or
a reason to fit a conversion curve. Forced update fallback and destructive recovery
are separate controlled maintenance qualifications, not extra first-print tasks.

## Native Klipper calibration and persistence

The generated setup uses the sourced starting offset of zero until a measured
probe offset is recorded. A persisted measured zero is valid; a starting zero is
not evidence that calibration has been performed. Full printing starts guarded
and the observer acknowledges only a matching loaded configuration and accepted
calibration. Explicit Setup mode remains blocked.

Under the reviewed physical procedure, use normal Klipper calibration tools:

1. Establish the intended warmed gantry/bed plane, then run the supported
   `PROBE_CALIBRATE` / `TESTZ` / `ACCEPT` interaction.
2. Issue normal `SAVE_CONFIG`. Klipper persists the result and restarts. There is
   no required transcription into Cockpit or separate hardware publication for
   this calibration-only save.
3. Wait for Klipper to become ready and Cockpit's calibration synchronization
   message to report acceptance. Confirm the persisted value survives reload in
   **Printer Hardware → Inspect changes → Configuration output, calibration and
   expert actions → Existing component calibration**. Pending/conflicting values
   are not a successful active calibration.
4. Before first extrusion, exercise the actual print-start levelling, Z-rehoming
   and mesh sequence in the reviewed thermal state, then verify the nozzle-to-bed
   reference. Record the active configuration hash for this phase.

The [pinned Klipper guidance](https://github.com/Klipper3d/klipper/blob/f0892d82b0f1c1228454f09eb508eddde2250f4b/docs/Probe_Calibrate.md#calibrating-probe-z-offset)
requires recalibration after changes to the motion system, hotend position or
probe location. With XY probe offsets, a changed bed tilt can also invalidate the
measurement and dependent mesh. QGL can change that relationship; it is not proof
of an offset's validity. The normal generated QGL → Z-rehome → mesh sequence is
retained, consistent with the [published Voron start example](https://docs.vorondesign.com/community/howto/EricZimmerman/SlicerAndPrintStart.html).
Whether this configured machine reproduces its calibrated reference is an attended
check. If it does not, stop, recalibrate after levelling and rebuild the mesh.

Supported native results are mirrored automatically against the applied hardware.
Unrelated root edits, immutable include drift and incompatible records are refused;
normal later hardware publication/restoration still requires stopped services.
Manual calibration fields remain optional overrides. If used, save, regenerate,
review and apply stopped; they do not authorize writing generated files by hand.
Replacement of affected hardware clears dependent measurements. The automatic
observer validates persisted data and loaded configuration, not physical accuracy.

## Optional heater PID calibration

Hardware selection does not require PID calibration. Supported Full configurations
can retain explicitly selected watermark control while PID is deferred. Do not
invent or borrow measured gains.

After thermal identity, limits and response have passed their reviewed checks,
use Klipper's normal PID calibration for the identified heater and agreed target,
then `SAVE_CONFIG`. The native result includes PID control and gains; automatic
reconciliation records them without manually copying numbers or changing an
advanced control selector. Wait for accepted synchronization and verify the active
control/gains and thermal response before printing.

If PID remains deferred, record the accepted watermark behavior and limits. Fine
sensor-curve fitting remains deferred; changing control mode does not identify an
unknown sensor. Keep this phase's result/configuration binding in the same session
record instead of repeating unaffected input checks.

## Handoff

The coordinator links this single result into H01/H02/H04/H05/H06, recording exact
passed phases and exclusions. Unresolved fitted parts, activation, calibration or
print behavior remain named dependencies with the next useful action. No H row is
closed from an empty form, a parser pass, an export or a publication receipt.


## Recovery media ready, 2026-11-19

Production source `c69618ea9ac060b8714d68c1751fd36bb653988c`; delivery wrapper
`766b0257c55be3675493e7cc38bb05bd2b73af66` differs only in the wrapper/fixture
among shipped source. Native explicit pin verifies source blobs, upstream gitlinks
and integration inputs. DTB is read from sealed compressed usr. Original production
images and receipts remain unchanged; failed first lookup/log remains preserved.

| Artifact | Bytes | SHA256 | Measured preparation |
| --- | ---: | --- | --- |
| Normal disk | 7,818,182,656 | `7cbf00915e670e999d86bdfa985889c564a5d982562211bade4831e4ef7968b9` | Six partition/SPL/environment readbacks and selected-software source/notice gate; Beelink NFS staging/readback |
| Internal recovery | 536,870,912 | `c95163aaf5f74feb2b4a3ce8e4af5ba68c96f77b20535f2482f2d0a63ec590fc` | Actual current-source construction/fsck/readback |
| Revision5 OTA | 545,130,926 | `42b5caa8b421e2a812d1300238656b75fb8af4f317cfdd9b03b04c67c75ecab5` | Trusted signature, streamed payload and embedded release checks; no installation/verity-install claim |
| Export SD | 738,197,504 | `b1d992da6b77d1c20abff03017e4ba28803e2fa53c595da08029688a2afe83e3` | GPT, SPL, all FAT payloads, root partition and both kernel manifest bindings; Beelink private staging/readback |

The exact blank SD is15,931,539,456bytes, CID-file SHA256
`599fd94c2cf7c3604aad8f72f28cbc9b48edf0e88016be0658a8b61f603a1ce3`.
USB is31,014,191,104bytes with its original FAT32 partition. Both remain
unmounted/unwritten; stable raw identifiers/policy stay in private preparation
records. SD removable=true is inferred from the actual pinned DTB, not a physical
observation; recovery must match the complete live policy before export.

Reviewed writer SHA256
`ab4ab55f2e3ad0d0e8f9e2b12786371c82e81c4ddd4e6d11e0b6fe0115685063`.
Independent assessment passes with conditions for only this card-prefix write and
conditional initial recovery boot/export. Owner authority is pending. Recheck all
target/usage/image facts immediately, run with assertions enabled and require full
direct readback; no tail write, GPT repair or resize. Keep the tested rescue SD.
Confirm actual idle/outputs/source/recovery state, perform orderly old-system
shutdown and observe completion before removing PSU and USB back-power for moves.
No heater, motion, MCU or eMMC installation action is covered. Stop on mismatch,
unexpected output, boot loop or admission failure; no repeated attempt by default.

Native actual-image helper prerequisite passed with synthetic legacy data; actual
backup conversion against the final image is still mandatory. Export and restore
retain separate immutable policies. Preserve/verify the original actual archive
outside the installation boundary before proceeding; an interrupted helper or tar
without its matching completed receipt is unusable. Calibration/identity persist;
inherited start permission is quarantined and fresh commissioning remains required.

Resources retain all prior consumption: source7,200seconds/1.25GiB ceiling with
5,200seconds/1,220MiB conservative charge; native18,000seconds/168GiB ceiling with
17,000seconds/166GiB conservative charge. Includes logical32GiB workspace, retained
failed attempts, compressed731 prototype, local loader and Beelink transfers; no
deletion credits. Original package/app/kernel/license inputs are retained.

These are construction/offline/native-source receipts, not installed hardware,
printing or release qualification. No new SD/USB/eMMC writes, printer service/boot
changes, outputs, deployment or public binary release occurred.


## SD card written, 2026-11-19

This post-source physical record supersedes earlier unwritten-card statements.
Validated source snapshots and historical evidence remain unchanged. The owner
explicitly authorised writing the new blank SD in Beelink and confirmed that the
tested rescue SD is available; authority covers this card write. The current
card CID digest differs from the historically tested rescue-card digest.

Fresh08:09:47Z preflight confirmed the exact SD capacity15,931,539,456bytes, CID-file
SHA256 `599fd94c2cf7c3604aad8f72f28cbc9b48edf0e88016be0658a8b61f603a1ce3`,
SD type, unmounted whole disk/child and unchanged reviewed writer/image. The
assertions-enabled reviewed writer independently rechecked source hash, target
CID/capacity, all child mounts/holders/users/swaps and held exclusive block FD.
One write completed08:11:24Z: exactly738,197,504bytes, offsetzero; fsync and
full direct-I/O prefix readback both match
`b1d992da6b77d1c20abff03017e4ba28803e2fa53c595da08029688a2afe83e3`.
No tail write, resize or GPT repair occurred. USB and printer eMMC were not targets.

08:13:10Z post-check confirms both expected partitions: FAT128MiB at32768sectors,
UUID `5356-3038`; ext4512MiB at294912sectors, UUID
`27ea34a6-fb05-4814-aaee-251071577ae1`. Both PARTUUIDs match the image recipe.
Whole/children are unmounted, with no holders or open users. USB is still its
original unmounted FAT32 partition. The first read-only collector assumed the
whole-disk `slaves` sysfs directory existed on partitions; corrected invocation
permits absence only for verified partitions while requiring the whole-disk
directory and retaining every usage/layout/identity check. No write was repeated.

Private exact write-receipt SHA256 `5150ebc7f55aba73be712a150aaa1037027af2d119a997579080e8df05a7aa21`;
post-check receipt SHA256 `38a642a9ab0d70d2f4ff0f9a8d78b373638b84aecfe887b11ff5de59ca921e34`.
Raw card identifiers, full receipts, failed collector diagnosis and unchanged
writer remain in the assigned private preparation directory and Beelink's
`/var/tmp/sv08-release-20261119/`. No credentials or owner backup were inspected.

Primary exact-write suballowance300process-seconds/1GiB was drawn from the existing
continuation, with conservative charge150seconds/740MiB. Cumulative native charge
is now17,150seconds/167GiB under18,000seconds/168GiB; previous source charge and
all attempts remain carried, without deletion credits. No printer boot or printing
acceptance is inferred from writing the SD.

Next: an attended first recovery boot/export under its reviewed conditions.
Establish current idle/output/source state, authorise orderly old-system shutdown,
observe completion and fully remove PSU/USB back-power before moving this SD and
USB into the printer. Keep the tested rescue SD unchanged. Current owner authority
does not cover shutdown/boot/export or an eMMC image write. Actual complete media
inventory must match the immutable export policy; any mismatch stops admission.
After successful export, independently preserve/verify the original archive before
conversion or installation. No physical printer/service, firmware, heater or
motion changes have been made.


## First recovery session, 2026-11-20

Owner confirms: “nothing is printing, the heaters are off, you may proceed as needed”
in response to the requested orderly shutdown/first recovery boot/export phase.
The previously tested rescue SD remains available. These facts and the completed
new-card write satisfy the corresponding conditions of the existing exact-operation
assessment; image, policy, loader, protected media and stop conditions are unchanged.

Fresh preflight observed original stable immutableB/`0.1.0-physical-update.2`,
release-revision2, no trial/pending image transaction, terminal historical update
phasefailed, automatic updatesdisabled, no package/firmware processes and inactive
Klipper. The first disposable collector refused all systemd jobs, including the
normal web-auth/Mainsail/graphical startup chain. The diagnosed correction permits
only those observed non-installation start jobs; all update/package/firmware and
unknown-job protections remain. No product code or service configuration changed.

An ordinary `systemctl poweroff` was issued once at04:58:15UTC. SSH closed before
the requester could acknowledge completion (exit255); positive independent serial
observations confirm all filesystems unmounted, all swaps deactivated, final sync
and `reboot: Power down`. This is not an inferred halt from SSH loss.
Immutable console prefix18,086bytes has SHA256
`c203a7d9ad20258d7d090f418bf16d3ebf710e0366b301d6929553d4d55b0d7a`.
Private shutdown confirmation, request transcript and collector-attempt diagnosis
are retained under `.sv08-release-20261117/first-export-20261120/`. No raw UART
transcript or private data is published.

The existing receive-only collector remains source SHA256
`5c4e6cd4f1e8039949c83654c1265ffad51c269230268ca445e4491d7bf2b0ed`:1152008N1,
no transmit and noHUPCL. Beelink transient unit
`sv08-export-capture-20261120.service`, mainPID107941, started04:56:30UTC;
RuntimeMaxSec900 and32MiB per-file limit bound its two log files to64MiB. This
is a live handle, not evidence of a new boot. Owner was given power-isolated
new-SD/USB transfer instructions, using the host slot used by the rescue SD;
stand the printer upright, keep Ethernet/PSUoff and reconnect USB serial only
after media is fitted. New boot/GUI/media admission/export are still unproven.

Before this phase, the coordinator allocated a bounded1,800seconds/4GiB continuation
for one capped capture, actual500MiB-class export and independently verified copies.
Cumulative native ceiling is19,800seconds/172GiB; previous17,150seconds/167GiB,
all attempts and logical32GiB workspace remain carried without deletion credit.
Source allowance is unchanged. Reuse current artifacts; no new OS image.

Stop on unexpected outputs, repeated boot, policy/auth/inventory/mount errors.
Actual complete media inventory, including expected SD-removable status, must match
the immutable policy. Preserve and independently verify the completed original
archive before target-bound preparation or any later installation. The allocation
and authority here do not claim commissioning, printing or release qualification.


## First SD boot and refusal, 2026-11-20

This supersedes the preceding request for manual power/screen handling. The owner
confirmed “New card fitted; hands clear”, distinguishing it from the old tested
rescue card. Coordinator controls are the existing Beelink `sv08-power` utility
(as its configured user), identified NC-wired HW-667 USB relay, and GLKVM. The
PSU stayed OFF throughout; only host USB power was restored once at 05:19:50 UTC.
The relay's off/restore operation received a specific independent assessment.

The card image `b1d992da6b77d1c20abff03017e4ba28803e2fa53c595da08029688a2afe83e3`
booted kernel `6.18.51-sv08-candidate1`. Its expected envelope/provider bindings
verified and the serial marker was `SV08_RECOVERY_VERIFIED: independent envelope
and compressed userspace`. GLKVM showed the actual recovery page after a modifier
key woke its blanked display. These observations establish this SD boot, not
successful export, normal installation or printing qualification.

`sv08-recovery-prepare.service` stopped at its full reviewed-inventory comparison:
“Observed media topology differs from immutable reviewed policy”. No source or
USB destination mount had occurred. The structured boot report shows only the SD
root and compressed `/usr` as persistent mounts, both read-only; other mounts are
kernel APIs/tmpfs. The particular mismatch is **unobserved**. The inferred SD
removable flag is a hypothesis, not a measured correction. Do not change the
policy or mount media manually to bypass admission.

GLKVM VT2 reached getty, but serial logs establish `can't exec /bin/login: No such
file or directory`. The documented convenience account is therefore unusable
through this path. A source read of the exact cached assembly confirms that the
pinned BusyBox has its login applet; a complete supported console repair and
actual login check remain required. No credential file was inspected.

A fresh independent assessment approved one guarded HID Power-key request. Actual
logind accepted it; at 05:37:00 UTC serial evidence confirmed all filesystems unmounted,
swaps deactivated and `reboot: Power down`. The 10,023-byte confirmation prefix has
SHA256 `db9e408cb8186ecc60d065fd8e265b48b969e29fdc69ba9c4b86b9e70096716a`.
Only then was USB power held off. Its immediate zero-delay enumeration assertion
failed; four later samples over 1.5 seconds observed bridge absent and relay present.
No off retry, automatic restoration or additional boot occurred. PSU remained OFF.

GLKVM capture used its installed producer/settings in a temporary process, with
cleanup on exit, without changing configuration/authentication or installing tools.
Retain failed legacy-socket, unsupported-JPEG, absent-producer, unavailable-SFTP,
missing-hook and stale-socket evidence. UART capture units `sv08-export-capture-
20261120.service` and `…20261120b.service` each reached their 900-second cap; the
later 300-second `…20261120c.service` is stopped with MainPID 0. No capture process
is presumed active after that point.

Private evidence is under `~/.sv08-release-20261117/first-export-20261120/`, indexed
by `first-boot-result-private.json`; raw stable device identifiers stay private.
The Beelink copies remain in `/var/tmp/sv08-release-20261119/first-export-20261120*`.
No actual user-data archive exists yet. The tested rescue, original eMMC, normal
image source and preceding evidence remain preserved.

Next prepare a diagnostic-only SD using the unchanged sealed recovery root,
kernel/initrd/DTB and media policy, appending only `systemd.debug_shell` for a
local temporary console. Rebind the SD-only loader to that exact script and
verify all bytes before requesting a card move/write. This avoids repeating the
historically stopped UART-input variants; proposed serial-controller preparation
was stopped after source reads, without a controller or any UART transmission.
The diagnostic boot will not count as normal production acceptance. Collect the
actual normalized topology before deciding any policy/source correction.

The diagnostic continuation carries every previous attempt and charge. Native
ceiling increases from 19,800 seconds/172 GiB by 1,800 seconds/2.5 GiB to
**21,600 process-seconds/174.5 GiB**; the 32 GiB workspace remains included and deleting
files earns no credit. Conservative prior charge is 19,400 seconds/167.016 GiB.
Scope is one card-based diagnostic boot/collection, reused payloads and SD-only
loader derivation; no normal/internal-recovery/OTA rebuild, installation or output
activation is included. The separate source ceiling remains 7,200 seconds/1.25 GiB,
with its earlier 5,200 seconds/1,220 MiB carried forward. The named implementer was
requested at medium effort for the disposable recipe; effective runtime effort
has not been independently observed. Source-only preparation, independent action
assessment, actual SD boot and still-open release acceptance remain distinct.


## Diagnostic SD ready, 2026-11-20

The diagnostic-only 738,197,504-byte image is now built and staged privately on
Beelink. SHA256 is `b50750e4a0cf6cc22684430c07082cd9bf97d4dce1bfd906979bc8111b21e819`.
The sole boot-script change appends `systemd.debug_shell` for the upstream local
tty9 root console. Full recovery root bytes remain identical (`0340048f251836ff030b2fc4d7195d84f4b9604a19bc84f49b3001f12304eada`),
as do kernel/initrd/DTB, policy and envelope/provider. SD-only loader configuration
and BL31 are unchanged; its volatile environment binds the new script digest.
The original script was reproduced byte for byte at its recorded header epoch.

Four retained source checks passed; actual regular-file assembly and GPT,
loader/root extent and all FAT payload readbacks passed. Parent inventories are
unchanged. Beelink's root-owned mode 0600 staged image also passed SHA256 readback.
This is a disposable diagnostic artifact, not an accepted release or physical
write/boot result. Receipts are `diagnostic-controller/card-build/{preparation,
readback}.json` and `diagnostic-staging.json` under the private phase directory.

The named independent action reviewer returned PASS WITH CONDITIONS for the exact
prefix write and one diagnostic boot. The writer differs from its previously
reviewed/tested predecessor only in image filename, image hash and receipt name;
its hash is `ebeee87cf55e48532fd154f1bfdd6081143c94961f1fc7c27d583480fbdf9f77`.
Fresh expected partition-layout checking is an **external precheck**, in addition
to its CID/capacity/unmounted/swap/holders/open-owner guards. Require full direct
write readback and a successful postcheck before any return-to-printer request.
No tail write, resize or GPT repair is authorised by this recipe. The review is
coordinator-transcribed in `diagnostic-action-review.json`; it is source-only
assessment, not an independently repeated hardware result.

At 05:51:18 UTC the coordinator freshly observed PSU OFF, printer bridge absent and
relay present. The current owner request is to transfer only the new SD from the
printer host slot to Beelink's reader, leaving the tested rescue aside and the
backup USB in the printer. Keep Beelink/relay powered. No write is attempted until
that card is physically present and fresh admission checks pass. After verified
write, request its return and explicit fitted/hands-clear confirmation before
capture-ready USB power restoration. Diagnostics may use only the supplied
read-only inventory/policy/mount/diskstats command. Existing automatic preparation
can mount media only if its unchanged complete policy passes; no export or
manual admission bypass is authorised. Observe mounts and ordinary clean shutdown.

The earlier 2.5 GiB diagnostic allocation omitted Beelink staging and the physical
704 MiB prefix. A recorded additional 1.5 GiB covers these copies without deletion
credit. The cumulative ceiling is now **21,600 process-seconds/176 GiB**, a total
continuation of 1,800 seconds/4 GiB over the earlier 19,800 seconds/172 GiB. Observed
local logical output is 2,217,648,108 bytes plus the retired 134,217,728-byte FAT;
staging adds 738,197,504 bytes and the planned physical prefix adds the same.
Previous charges/attempts remain carried. The source allowance is unchanged.


## Diagnostic SD written, 2026-11-20

The owner confirmed the new card in Beelink's reader. At 06:55:50 UTC the fresh
precheck matched its exact CID/capacity, expected two-partition layout and
filesystem IDs, with no mounts, swap, holders or open users. Root-owned staged
image and writer hashes matched the reviewed bindings. PSU OFF and USB hold-off
were independently observed through the coordinator's existing controls.

One prefix write completed at 06:57:41 UTC. All **738,197,504 bytes** passed full
direct readback against diagnostic image SHA256
`b50750e4a0cf6cc22684430c07082cd9bf97d4dce1bfd906979bc8111b21e819`.
No tail write, resize, GPT repair or retry occurred. The 06:58:08 UTC postcheck
matched capacity, partition extents/IDs and CID-file hash
`599fd94c2cf7c3604aad8f72f28cbc9b48edf0e88016be0658a8b61f603a1ce3`,
and confirmed both partitions unmounted with no holders/slaves/open users. The
backup USB stayed in the printer; no assertion about a Beelink USB device was
substituted. Original rescue and printer eMMC remain preserved.

At 06:58:33 UTC PSU was still OFF, printer bridge absent and relay present.
The owner is now asked to return only this new SD to the host slot, keeping
Beelink/relay powered, and confirm fitted/hands clear. No diagnostic boot has
occurred. Start the bounded receive-only capture before the one reviewed USB
restoration; verify kernel/envelope/provider and diagnostic argument before
collecting the actual media topology through the supplied local command.

Private receipts/logs remain in the phase directory, indexed by
`diagnostic-write-phase.json`; their Beelink originals are
`diagnostic-card-write-private.json` and `diagnostic-card-postwrite.json` under
`/var/tmp/sv08-release-20261119/`. Source/script hashes, actual prefix/readback,
postcheck and pending handoff are bound separately from future boot acceptance.
Conservative cumulative native charge is now 20,150 process-seconds/171 GiB
against the unchanged 21,600 seconds/176 GiB ceiling, including prior attempts,
transient FAT, staged copy and physical prefix, without deletion credits. This
passes only the SD-write step; export, installation and printing remain open.


## Measured-policy continuation, 2026-11-20

The diagnostic measured two SD-policy differences: removable false rather than
true, and a different final CID byte (printer `e1`, reader `01`), with the other
15 bytes unchanged. No identity normalization or relaxed comparison is introduced.
The correction uses the exact printer observation for the recovery/media/SD-boot
roles; source and USB destination identities stay unchanged. Actual normalized
media now exactly matches the corrected profile. The old profile is preserved.

The diagnostic boot observed only SD root and `/usr` persistent mounts, both RO,
and zero SD/eMMC/USB block-write counters. An ordinary reviewed Power-key request
produced clean unmount and `Power down`; USB was then held off and observed absent.
No export occurred. Preserve the evidence before preparing the next SD image.
The missing `/bin/login` remains an explicit supported-recovery follow-up; the
temporary debug console is diagnostic-only and must not enter the export image.

A bounded continuation adds 1,800 process-seconds/8 GiB for the corrected SD
policy/envelope/payload/loader/image, staging/write, and actual initial export
with independently verified preserved copies. Cached userspace and original
normal/internal-recovery/OTA artifacts stay unchanged. Cumulative native ceiling
is **23,400 seconds/184 GiB**, carrying all previous attempts and copies without
deletion credit. Conservative prior charge is 20,800 seconds/172 GiB. Source ceiling
remains 7,200 seconds/1.25 GiB. Native workspace has 9,543,946,240 bytes free before this
phase. This grants no new installation, MCU, motion or heater action; changed SD
bytes/policy require their own operation assessment before a write/boot/export.


The diagnostic's actual local tty9 console was observed before the one supplied
read-only command was entered through GLKVM. Structured output has private SHA256
`759221f6b9ac255fa486807b0cdd9d41c03cde781091cfe11e94417ad0b947d6`;
`media-diagnostic-private.json` and `media-mismatch-sanitized.json` retain raw and
sanitized records in the phase directory. All three media are present; only the
SD removable flag and CID trailer differ. The SD's partition layout is identical.
Preparation had inferred removable status from DTB and reused the reader's CID;
those were not measurements of the printer kernel. Future target policies must
use actual target-kernel observations rather than assuming reader properties
are interchangeable. No identity byte is masked or ignored by this repair.

After the single reviewed Power-key request, serial confirmed clean unmount and
`Power down` at 07:46:14 UTC. The 78,948-byte confirmation prefix SHA256 is
`c569da8707f6197b0459cb932e4027902918182306bec7f2f822a23e17a8cb14`.
USB hold-off was observed in five samples at 07:47:05 UTC, with PSU OFF and relay
present. Capture `sv08-export-capture-20261120d.service` is stopped, MainPID 0.
There is no remaining diagnostic shell or presumed active receiver. The next
export image omits the diagnostic flag and preserves both manifest checks.


Offline replay of the recorded mount list exposed another concrete failure:
`admitted_system_mount` rejects `/sys/fs/selinux` (`selinuxfs`) with the measured
root/source/options tuple. The policy-only image passed construction/readbacks but
is **quarantined before staging or another card request**. The same source task
is reopened under its existing run, C1–C5 and allowance history. Its prior
validation remains historical at `3e4b833`/candidate `0c8aad2`; no old evidence
hash is refreshed. Source repair admits only the exact measured kernel API and
restores BusyBox console login with a separate volatile home. No SELinux control
or media protection is disabled.

The existing component-identity path permits a fresh corrected standalone SD
recovery at new clean source R while retaining the unchanged c696 normal/internal
recovery/OTA artifacts. Its stale runtime assembly/cache may not be relabelled:
fresh assembly/SD derivation/build from cached pinned packages is required.
No normal 7.8GB image rebuild or mixed-source unified release claim is needed for
this initial backup component. Final release convergence remains a separate gate.

A further 6 GiB native-output continuation covers the demonstrated source repair's
fresh recovery roots and superseded policy-only outputs without deletion credit;
ceiling is now 23,400 seconds/190 GiB, with time unchanged. Source output ceiling
adds 512 MiB to 1.75 GiB (time 7,200 seconds unchanged) for focused source/disposable
checks and source-bound records. Native measured old assembly sizes are 801,287,439
and 923,001,001 bytes; the private workspace has sufficient space for fresh roots.
Do not use the quarantined image or request media movement until fresh code,
component-source qualification, byte checks and action assessment pass.


## Corrected recovery component ready, 2026-11-20

Source `9eba1cdbf955a316940a2f98fccf1904d37d6319` fixes the exact measured SELinux API
admission and missing console login, with a separate volatile UID/GID1000 home.
The four source paths passed 74 focused and 61 related unique checks (135 total).
The related activation fixture initially used forbidden `/tmp` ancestry; its
16 failed cases passed with the assigned private TMPDIR, retaining the guard and
failed log. No unchanged successful checks were repeated. Root GUI HOME and init
are unchanged. Actual login remains a next-boot check.

Native fresh assembly of 285 pinned cached packages passed in 210.593 seconds,
SD derivation in 35.414 seconds, filesystem build in 222.982 seconds, and standard
payload preparation passed (475.169 seconds total). No old assembly/cache was
relabeled. Corresponding project source verified through anonymous immutable
HTTPS archive bytes for 9eba1cd; no overall release/redistribution claim follows.
Normal/internal-recovery/OTA artifacts retain their truthful c696 provenance.

The 704 MiB image SHA256 is
`acc875e91bddd7e1f4dcf7a112adfba45db18b903a572f02f0fef7cca82aa212`.
Actual GPT, SPL/root extents, every FAT payload, zero eMMC environment regions
and both boot-manifest bindings passed readback. Kernel/initrd/DTB, SD-only
configuration, BL31/DRAM/rail settings are unchanged. No debug argument remains.
The corrected profile matches all observed media and updates all three SD roles;
reader-side writer CID remains its actual reader value, not the printer trailer.
Beelink staging is root-owned 0600 and its complete readback matches the image.

The independent changed-image assessment returned PASS WITH CONDITIONS for exact
prefix write, one host-only boot, actual login and conditional GUI export. Fresh
power/card/layout/inactivity/hash checks, direct write readback, preparation and
live archive plan/size/free-space/FAT limits remain mandatory. Backup-copy private
destinations and capacity must be bound before copying; no unspecified destination
is covered. No eMMC installation, MCU, motion or heat operation is included.

Source fixes are integrated/pushed in draft PR39 at 7f4e77a; all four hosted workflows
pass there: package/release 44700471421, agent 44700471431, deterministic Cockpit
44700471396 and installed Cockpit 44700471417. Runtime/scripts/config/tests match
source 9eba1cd byte for byte. The source task remains running for the current
acceptance/evidence continuation; old validated records remain historical.

Private evidence is under the phase's `kernel-api-fix/`: `binding-check.json`,
`native-build.log`, `native-qualified.log`, `card-build/readback.json`,
`action-packet.json` and coordinator-transcribed `action-review.json`; staging is
`fixed-export-staging.json` in the phase root. The exact staged writer hash is
`e78131a73fd8caf7ebcc45948c6719272e4d51817f7e78575fecec8196ac2fdb`.
Current handoff requests the new card back in Beelink's reader, with the old
rescue aside and backup USB unchanged in the printer. No new physical write or
export has occurred since the diagnostic. Cumulative ceilings remain 23,400 seconds/
190 GiB native output and 7,200 seconds/1.75 GiB source; all prior/quarantined outputs
and attempts carry forward without deletion credit.


## Setup media — 2026-12-24

The reviewed restore profile binds the refreshed eMMC inventory, previously
measured SD and USB identities and the installation receipt for A revision 4.
Its SHA256 is `f9919479cdd33785e41becdebc6746c7cfed76868ee0e71e85c0e419de4ab6a4`.
Recovery uses the retained 76451a0 root. The b7ebe0b converter fix did
not change runtime files. The new envelope, provider, source qualification,
installed owner and restore modules, filesystem check and boot payload
bindings passed. Native ARM KVM with a Debian guest kernel verified the
selector's two read-only flags and unchanged guest disk only.

The assembled SD passed loader, GPT, payload and filesystem checks. The
controller-specific CID trailer difference matched the November measurement.
Both exact pins were retained. After independent assessment the SC16G
received exactly 738,197,504 bytes. Direct readback matched SHA256
`ce3c82e92dc7a3b2f7962fa9c11db437f4eb3c7f649d8fb518b91de46ce518c0`.
The layout and inactivity checks passed. The old rescue remained intact.

Review rejected automatic temporary-directory cleanup that could delete
USB contents on an unmount failure. That version never ran. The reviewed
replacement uses nonrecursive removal only after verified unmount.
The original archive and independent local copy matched. The only new
USB file was `installation.tar` (503,930,880 bytes, SHA256
`4289c9af5325943f2ef3f1b7bb5998e989bdc4873f1fdfb6025ed3e802385743`).
After a read-only remount both archive hashes matched. Both devices were
unmounted with no open users. The PSU was off and the printer bridge absent.

Private evidence is indexed by `setup-20261224/receipts.sha256`. Media
verification added 1,500 seconds and 1 GiB. Intake reserves 5,400 seconds
and 128 MiB, retaining prior charges. Startup can replay the eMMC data
journal before any UI action. Setup boot, enrollment, activation, normal
login and physical restore remain unproven at this checkpoint.

## Installed partition inventory — 2026-12-24

Beelink initially reported removal of the newer card. The owner confirmed
reinsertion. Querying the suspended Realtek reader's USB descriptor woke
it and the SC16G identity matched. No power policy changed.

Following independent assessment and the owner's hands-clear confirmation,
USB power was restored at 00:09:27 UTC with the printer PSU off. The old
rescue SD loaded its verified userspace. Its SSH key matched this boot's
serial fingerprint. One read-only inventory matched the development eMMC
identity and all six partition numbers, offsets, sizes and partition UUIDs
against the verified 9eba1cd composition. Each filesystem reported a UUID.
Both boot partitions were FAT and both roots, recovery and data were ext4.
No eMMC partition was mounted. Written sectors stayed at zero.

Shutdown reported all filesystems unmounted, one remaining loop device,
final sync and Power down. USB power was disconnected at 00:10:24 UTC.
Five observations confirmed bridge absence and the PSU remained off.
Private receipts are indexed by `installed-20261223/receipt.sha256`.
No normal boot or owner enrollment occurred. Offline setup preparation
reserves an additional 2,700 native seconds and 10 GiB, retaining all
prior charges in `setup-20261224/allocation.json`.

## Installed image readback — 2026-12-23

After explicit owner confirmation, the coordinator selected Yes visually
and confirmed once at 03:09 UTC. The attended application reported
“Complete image-range write, flush and readback matched.” for the
[9eba1cd image](#installation-preparation--2026-12-23). At 03:23 UTC the same
process had closed both descriptors. Its 7,818,182,656 bytes written agreed
with the eMMC count of 15,269,888 sectors. Two observations showed no
in-flight I/O. The write covered only the image range.

The NFS source was unmounted. The rescue system reported all filesystems
unmounted, one remaining loop device, final sync and Power down. The USB
relay was held off at 03:23:43 UTC. Five checks found the bridge absent
and the relay present. The PSU stayed off. Private evidence and hashes
are in `attended-20261223/matched.json`. This verifies installation only.
First installed boot, owner setup, physical restore and commissioning
remain open. The next observation reserves 1,800 native seconds and
64 MiB with earlier charges retained in `installed-20261223/allocation.json`.
Independent assessment rejected the proposed early normal boot before
owner setup. The same allowance now covers only a rescue inventory and
shutdown (`installed-20261223/amendment.json`). No further boot occurred
during this change of plan.

## Attended image confirmation — 2026-12-23

The verified old rescue booted on USB power. The offered SSH host key
matched the fresh serial fingerprint. An inventory reporting error attempted
to read a partition offset for a hardware boot area. After independent
reassessment the report listed those areas separately, keeping all safety
checks. The intended 31,272,730,624-byte eMMC had six partitions, no mounts,
holders or swap and zero writes. The rescue root was read-only.

Independent assessment covered volatile staging of the unchanged attended
application and one conditional write after explicit confirmation. The
display service ran with restart disabled. The application checked the full
9eba1cd image over the read-only Beelink NFS mount. At 03:06 UTC the
display showed the expected SHA256, 7,818,182,656-byte size, matching
controller and target, replacement warning and No selected. The eMMC
write counters were still zero. Private evidence in `attended-20261223/`
includes the assessment, inventory, service configuration hashes, counters
and screen captures. This checkpoint establishes no write or installed boot.

## Installation preparation — 2026-12-23

The USB and newer card matched their recorded identities in Beelink. A
private read-only USB mount and two private, independently read-back copies
agreed on 503,408,640 archive bytes. The production restore scan verified
560 entries and 502,821,266 payload bytes without extraction. The USB was
unmounted and neither removable device was written.

The first offline conversion rejected journal metadata. Its retained-data
comparison started one level too deep to verify ownership of the state
directory. [The converter correction](https://github.com/drew442/sv08-mainline/commit/b7ebe0b64367ce1d24a900f21dce56f727d1bb77)
keeps the archive boundary for validation. The first fixture attempted to
create an existing journal directory. With that input corrected it reproduced
the failure before the fix. All 13 root installation and legacy checks then
passed, including wrong-owner refusal. All four hosted checks passed.

The corrected production CLI converted the actual immutable B revision 2
export for the previously assembled 9eba1cd A revision 4 image. It verified
the image and receipt, read the actual normal A manifest using read-only
mounts, preserved original generations and registry and verified a disposable
restore. No inherited start permission was present. Fresh commissioning is
required. The 503,930,880-byte derived archive passed independent hash and
compressed-copy readback. Private receipts and failure logs are under
`legacy-reseat-20261223/validation/`. Temporary image and extracted working
copies were retired. Neither private archive is on the network share.

Both GPT headers and tables passed CRC, disk GUID and six partition record
checks. The existing read-only Beelink NFS share now stages
`sv08-supported-candidate-9eba1cd.img` with SHA256
`ab23df488d56d691780480430eac7c88a9671cdf1d9355c3926cacc7270c7d18`.
Only the redundant c69618e stage was retired after matching the retained ARM
copy. The earlier selector and recovery limitations of this image still
apply. The independent SD export fix is separate.

Use the [attended procedure](../decisions/20261002-h12-scope-reduction.md)
and [tested H12 application](host-h12-attended-sd-session-20261003.md).
Both application hashes match the earlier physical evidence. Require current
target and recovery checks, exact-operation assessment and an affirmative
answer at the actual write prompt. No physical installation or restore has
occurred. The additional native allowances total 10,200 seconds and 23.375
GiB including the reserved intake session. Source adds 900 seconds and
0.5 GiB. All prior attempts remain charged.

## Recovery export pass — 2026-12-23

The owner reseated the same SC16G. The USB-only boot at 01:41 UTC started
the 76451a0 export image with the expected SD root and both verified bindings.
The cause of the previous silent start remains unknown. Physical login and
storage preparation passed. The SD and eMMC disks and respective partitions
all reported read-only. Root and source had journal replay disabled. The
source also disabled devices, execution and setuid. The USB destination was
writable. The recovery account had a private mode 0700 home.

The first screen reported missing state until Refresh. Save user data then
offered the expected USB destination. Review matched the 560 entries,
480.6 MiB estimate and seven disclosed omissions. One Apply produced
a success message confirming archive readback. Keep the archive private.
This export-only build does not offer restore. No claim of independent
archive validation, restoration, installation or commissioning follows.

Shutdown reported all filesystems unmounted, a remaining loop device
(the boot report showed read-only SquashFS on loop0), sync and Power down.
At 01:46 UTC five samples confirmed USB bridge removal with the relay
present and the PSU off. Capture stopped. Private evidence and hashes are
in `legacy-reseat-20261223/export-evidence.json`.

## Development host power-off — 2026-12-23

The owner accepted the risk of one forced USB power-off and confirmed that
all existing project-created data on this development printer host may be
discarded. This supersedes the earlier requirement to preserve that specific
dataset before installation. Release requirements for backup, restore,
update preservation and rollback remain unchanged. Protect the separate
tested rescue card and keep private data out of published evidence.

After checking the PSU was off, both USB identities and the reviewed relay
helper hash, the coordinator sent one off command at 01:34:34 UTC. Five
one-second samples confirmed bridge absence and relay presence. The PSU
remained off. No orderly shutdown or filesystem integrity is inferred.
Private evidence is in `legacy-export-20261221/forced-off-result.log`.

One same-card reseat and monitored USB-only boot is prepared pending fresh
owner confirmation. The existing boot and export checks still apply. The
continuation in `legacy-reseat-20261223/continuation.json` adds 1,800 native
process-seconds and 1 GiB, retaining prior attempts and charges.

## Silent host after card swap — 2026-12-21

After the owner confirmed the verified SC16G was fitted and hands clear,
the reader was empty, the PSU off and the printer bridge absent. Receive-only
capture started at 02:10:24 UTC. USB power was enabled once at 02:10:26.
The expected bridge appeared and capture acquired it one second later.
At 02:14:39 the same process still owned the port with zero received bytes.
Two GLKVM captures showed no live video, the keyboard remained unattached
at each check and the wired address did not answer. No host input was sent.

The loader exactly matches the last successful export boot after replacing
the embedded boot script SHA256. Kernel, device tree and initrd match.
The previous eMMC fallback produced UART within a second and enumerated
the keyboard before mounting original data writable. Neither boot path is
confirmed here. The absence of output does not establish a terminal halt.

Two independent assessments declined a power cut on silence alone. A
writable fallback would put the original at risk. Keep USB enabled, PSU
off and media in place pending positive evidence of a safe stop or absence
of host power. Private observations and conditions are in
`legacy-export-20261221/silent-review.json`. No export or installation
was requested.

The owner subsequently confirmed the host power LED was on. The receive-only
capture ended at its 20-minute limit at 02:30:24 UTC with zero bytes. There
was no continuous serial observation after that point. At 06:53 UTC the
bridge was still present, the PSU was off, the wired address failed ARP,
the GLKVM keyboard was unattached and a fresh video capture matched the
earlier no-signal frame. The LED confirms power only. No relay change was
made. Leave the card in place pending a verified shutdown route.

On December 23 the owner reported no Ethernet link or activity lights
with the cable connected to the shared switch. At 00:47 UTC Beelink had
carrier and reached GLKVM and the A733 host. Printer ARP failed. The video
frame still matched the no-signal capture and the keyboard was unattached.
The PSU remained off and the USB bridge remained present. See private
`switch-20261223.log` and `switch-20261223.jpg`. The serial capture had
ended on December 21. These checks do not prove storage is idle.

Independent reassessment found no proven safe stop. With no usable shutdown
channel, a single forced USB power-off would require a separate owner decision
accepting possible corruption or loss of the unbacked original data. No such
action was taken. Do not move media while the host is powered.

## Original filesystem compatibility — 2026-12-21

The old SanDisk rescue booted with PSU off. The fresh UART key matched
strict SSH. The reviewed 60-second private scan checked the original eMMC
identity and disk and partition read-only state before and after mounting
with journal replay disabled. It inspected 567 entries without reading regular
files or following links. No other filesystem was crossed. The mount and scan
closed. Linux reported successful unmount and Power down before USB hold-off.
Five samples confirmed bridge absence and the PSU remained off.

Two stale diagnostic terminal links accompanied the two sockets. The
boot-health and commissioning-health journal directories inherited the group
bit and had mode 02700. Image-job bookkeeping contained only two zero-byte
lock files without a committed manifest. The private scan digest is
`5f3562f7e1f44f21ec44b0fef801bd13e15e7d2e02f44e96d68e8544d82569ba`.

[Recovery changes](https://github.com/drew442/sv08-mainline/commit/76451a06141c321feed9e0363db8bbfce2fecea7)
keep the observed temporary endpoints and lock-only directory in both
inventory rechecks. Version 2 media export discloses the omissions. No history
directory without a manifest is archived and no manifest is invented. Other
history rules remain in force.

The [history requirements](../features/host-image-history-rollover/record.json)
and [format contract](../features/host-image-history-rollover/storage-format.md)
protect committed histories and forbid reconstructing missing manifests.
The measured directory had no fence, history objects, temporary objects or
receipt bytes. The read-only history reader treats that layout as uninitialized.
Only the two empty, singly linked private locks and their directory qualify for
this omission. No saved history is inferred from them. Any extra object rules
out the exception. Ordinary export still refuses a missing manifest, and
isolated history restore still requires one. This evidence gives no authority
to remove anything on the original or to enable writes on a restored system.

Restore accepts the two health directory modes
only under the validated journal with matching group and root ownership.

A private disposable fixture recreated the measured paths, types, file sizes,
owners and modes using synthetic regular-file contents. Export produced
503,408,640 bytes against a 503,904,670-byte estimate. Restore matched all
560 retained nodes and ordinary re-export preflight passed. The seven omitted
nodes were two sockets, two temporary terminal links and two empty locks with
their directory. The real GTK review with fixture details fit 1024×600.
A separate GTK selection and archive readback passed. All 94 additional contract
tests passed with private scratch. The initial combined ownership fixture lacked
its destination label and passed after the test input was corrected. All four
hosted workflows passed at 76451a0. No actual backup is established by the fixture.

The ARM build at 76451a0 passed the public project-source check, provider
and policy comparisons, changed SquashFS file checks and filesystem check.
Native ARM KVM verified sealed userspace, both read-only flags changing
from 0 to 1 and an unchanged guest disk using the pinned Debian guest kernel.
The H616 kernel still needs physical testing with this image. GPT, SPL,
root, FAT payloads and the two manifest bindings passed readback. The
738,197,504-byte image staged on Beelink matched SHA256
`8ccb801db7e3fc3fb1773ce4845407f45276e25b7cb3e7274280d293cde1e3dd`.
This is a private export image. Normal, internal recovery and update artifacts
still predate these changes.

Independent review passed with conditions for the exact new-card prefix,
one USB-only boot after fresh owner confirmation, conditional GUI export
and verified private copies. See `action-review.json` for the required live
checks. Beelink's reader was empty at staging. No card write, installation
or actual export occurred in this step.

After the owner returned the newer SC16G to Beelink, the identity,
capacity, partition layout, inactivity, staged image and helper checks passed.
At 01:34:44 UTC all 738,197,504 bytes written matched the image SHA256
on direct readback. No tail write, resize or repair occurred. Both partitions
passed postcheck with no mounts or users. The PSU remained off and the USB
bridge was absent. See `prewrite.json`, `write-result.json` and `postcheck.json`.

Private evidence is in `link-diagnosis-20261221/` and `legacy-export-20261221/`.
The scan and build continuations add 3,300 native process-seconds and
14.0625 GiB. Source adds 600 seconds and 4.25 GiB including both synthetic
round trips. Prior charges and failed attempts remain counted.

## Socket fix and SD staging — 2026-12-21

[PR 39 at 372a85b](https://github.com/drew442/sv08-mainline/commit/372a85baef4aea013fdcefc25b890e1d4da503cc)
retains both observed diagnostic sockets in the inventory and review fingerprint.
Only those exact paths with socket type on the source filesystem are excluded
from the archive. Review reports the omitted count. Regular files at either
path remain payload. Both inventory rechecks still detect changes.

All 132 selected local cases passed across the ordinary, assigned-scratch and
root ownership runs. All four hosted checks passed at that revision. The
native ARM build used a private 6 GiB filesystem to preserve existing outputs.
The initial shell trap quoting failed before assembly. The corrected run
passed all four stages, filesystem checks, anonymous project-source verification,
full media policy comparison and readback of both changed modules from SquashFS.
Native KVM with the pinned Debian guest kernel showed both read-only flags
transition from zero to one, verified the compressed userspace and left the
guest disk unchanged. The production H616 kernel and initrd match the December 4
export image. This VM check did not run an actual export.

The initial loader check caught an Ubuntu compiler package change from
`13.3.0-6ubuntu2~24.04.1` to `13.3.0-6ubuntu2~24.04.2`. A fresh build
verified that only the compiler comment changed in the configuration. All
743,753 loader bytes matched the earlier export loader after substituting just
the compiler string and expected boot-script hash. SPL was identical.
GPT, loader, FAT payloads and root partition passed readback. The staged
738,197,504-byte file on Beelink matched SHA-256
`64bdf5074b38164f00594621203600d9a8049f3bd0fd3c259fbbb7671657b88d`.
Independent assessment passed conditionally for the exact new card, one
USB-only boot and export after fresh checks. Review must report exactly two
omitted sockets.

At 00:50 UTC the newer SC16G passed identity, capacity, layout and inactivity
checks, a 738,197,504-byte write and full direct readback matching the staged
digest above. The remainder of the card was untouched. Both partitions passed
postcheck with no mounts or open users. PSU off and USB bridge absent were
confirmed before requesting the swap.

After the owner confirmed placement, a USB-only boot at 00:54 UTC verified
the expected kernel, envelope, provider and media preparation. The public
account had UID 1000 and a private home. Both disks and relevant partitions
were read-only, both ext4 mounts used norecovery and the USB destination
mounted read-write. The public account could not query USB free space directly.
Refresh enabled Save user data. Review passed the special-node inventory
but stopped at “Recovery link requires a real state directory and regular
registry”. No final plan, omission count or archive was produced.

The host unmounted its filesystems and reached Power down. USB was held
off at 00:58 UTC with five bridge-absent observations and PSU off.
Private evidence is in `socket-export-20261221/physical-result.json`.
The earlier scan did not retain symlink metadata. A separately assessed
old-rescue scan will record link text without following links, plus inode,
mode and size metadata for offline validation. Its continuation adds 900
process-seconds and 64 MiB with prior charges retained.

Private receipts under `socket-export-20261221/` include `build.json`,
`qualification.json`, `vm.json`, `loader-receipt.json`, `readback.json`
and `image-staging.json`. The continuation adds 2,400 process-seconds and
14 GiB to the native ceiling, retaining earlier attempts and output charges.
Existing normal, internal recovery and update artifacts remain unchanged.

## Rescue diagnosis — 2026-12-20

Beelink returned with the USB bridge already connected and printer PSU off.
The initial SSH key lacked boot evidence and was never trusted. Following
independent review, one GLKVM Power key requested normal shutdown. Fresh
serial output showed all filesystems unmounted and Power down before USB
was disconnected. Five samples confirmed bridge absence.

One reviewed USB-only boot matched the independent SD loader, root, envelope
and verification marker. The fresh UART host fingerprint matched strict SSH.
The scan bound the old SD and original eMMC identities and checked disk and
partition read-only protection before and after a private ext4 mount with
journal replay disabled. It inspected 567 entries, finding two Unix sockets
from earlier sensor observations, zero other special nodes and zero filesystem
crossings. No file contents were read. The scan exited successfully and the
closure check found no surviving process or diagnostic mount.

Authenticated shutdown reached all filesystems unmounted and Power down.
The first post-OFF observation failed. Without sending a second command,
the coordinator confirmed serial disconnect, five bridge-absent samples,
relay present and PSU off. Both capture units stopped. Private evidence under
`original-inode-boot-20261204/old-rescue-20261220/` includes scan SHA-256
`14ce54de53ef56be7afef3dda25add237faab4137195e671be5cce78fbee8e01`
and UART SHA-256
`8a511db07261ccbc4a9559ec39d2859fb3da6bd69dadd4bcdf74d24a4a1edda1`.
The rescue image emitted a sudo hostname lookup warning. No archive or
installation was attempted. The source repair adds 300 process-seconds and
64 MiB to the previous source ceiling, retaining prior charges. The ARM
runner was unreachable for image work.

## Old independent rescue media verified — 2026-12-04

After the owner put the old SanDisk SD in Beelink's reader, a read-only check
matched its reader CID digest `1bbe0b9820fab74cd1e0027bbec1cd752c8049fa0ae8b03d0f0c64834b4dd224`.
All 738,197,504 prefix bytes matched the restored independent image SHA-256
`2b0a6fa177515652722b53c0a7f306c3fb452c84b1af1ffa4dc01ab5c8ed0040`. The
743,753-byte loader at offset 8192 matched
`4def569998f4315d78687450276f9c1499b9d9b1eed03015044bf4177f8603e3`.
The printer PSU and USB power were both off after the check. The owner was
asked to fit this verified card and confirm hands clear. The new SD stays aside
and the backup USB stays in the printer.

The private `original-inode-boot-20261204/rescue-reader-readback.json` binds the
measured card to the preboot review. The diagnostic will bind the rescue SSH
key to fresh UART output, confirm the old SD root and original eMMC identity,
and scan inode metadata from a private read-only mount. Actual rescue boot and
the cause of the export refusal remain pending.

## Original-system diagnosis halted before Linux — 2026-12-04

The new SD was back in Beelink's reader with the expected CID and capacity.
After independent review, PSU and relay checks and receive-only capture enabled
one original-system USB-only boot at 04:31:31 UTC with the main PSU off. The
console stopped at `SV08-DRAM: final size validation init failed` and the SPL
reset message. No storage-loading or Linux marker appeared, so the inode scan
could not run. The earlier observed intermittent memory initialization failure
does not explain which entry blocked the backup review.

A separate stop assessment reviewed the terminal capture and the loader's halt
path. After the capture stayed unchanged through a longer observation, USB was
held off at 04:33:06 UTC. Five samples confirmed the printer bridge was absent,
the relay was present, and the PSU was off. Capture stopped. The 1,794-byte
console SHA-256 was `762680042ec105f9e63d9a9273ea2b17f654ed26a8353bfe2db3da9e2a6902dc`.
Private evidence and the bounded scan are under `original-inode-boot-20261204/`.

The tested SanDisk rescue SD has earlier authenticated SSH and private
read-only ext4 inspection evidence. It supplies a separate route to the inode
diagnosis with fresh board, boot, identity and mount checks. The new SD remains
in Beelink's reader. Neither SD was written during this attempt.

## Reseated SD boot and export review — 2026-12-04

The owner confirmed the exact reverified card was fitted and hands were clear.
Fresh power and reader checks passed and the receive-only capture was active
before USB was restored at 01:52:06 UTC. The expected SD loader, kernel root and
both recovery manifest bindings were observed. The sealed userspace verified
and `sv08-recovery-prepare` completed on the actual H616. The original eMMC data
partition and recovery SD root mounted without journal replay. The public local
login succeeded as UID 1000 with the expected mode-0700 home. The console showed
both whole-disk and partition flags read-only for the SD and the source eMMC, and
the reviewed destination mounted as FAT on `/dev/sda1`.

The first render showed stale status. Refresh exposed Save user data. Selecting
Backup USB drive and Review produced the installed exporter's refusal:
“Export requires regular files/directories on the source filesystem; links and
special files are not followed”. The inventory uses that error for a different
filesystem or an unsupported inode type, so the exact trigger remains unknown.
The plan failed before an Apply action or any archive creation. No source entry
was removed or excluded and no installation was attempted.

One ordinary shutdown unmounted all filesystems and reached `Power down` at
01:57:26 UTC. USB was held off at 01:57:45 with five bridge-absent samples,
relay still present and PSU OFF. Capture stopped. The runtime evidence and
screenshots are preserved privately in `reseat-boot-20261204/`. The final
70,945-byte console capture matches SHA-256
`32670029d41458bca58e7006ce19200ec00879d1286153aedaca9884b6742f18`.

Return of the new SD to Beelink was requested so the authenticated normal system
can supply a bounded inode metadata diagnosis. Keep the old rescue card aside
and the backup USB in the printer. Actual boot, login and preparation now pass
for the replacement image. A complete verified export and independent copies
are still needed before installation.

## Returned SD verification and shutdown — 2026-12-04

Beelink access returned. The card in its reader matched the expected CID hash,
15,931,539,456-byte capacity, partition geometry and filesystem identities.
The exclusive read-only check found no mounts, holders or open users. Direct
readback of all 738,197,504 bytes matched
`213e6c77a59d1788aa48ccd8896b6689cb46726b2f5e4a95e0a1fc80f3dbd37d`.
The card passed this check after the failed boot and subsequent power cycle.

The main PSU was OFF and the USB bridge was present. Authenticated observation
found normal immutable slot B, release `0.1.0-physical-update.2`, no trial or
pending update, automatic updates disabled and printing services masked and
inactive. The current Linux `mmc1` is attached to the SDIO radio controller and
the card socket is on `mmc2`. Linux numbering can vary across boots, so that
mapping does not identify the controller behind the earlier timeout. The cause
of the prior SD boot selection remains unknown.

After a fresh independent assessment and receive-only capture readiness, a
single ordinary power-key shutdown unmounted all filesystems and reached
`Power down` at 00:09:18 UTC. USB hold-off at 00:09:30 was confirmed by five
bridge-absent samples with the relay present and the PSU OFF. Capture stopped.
The primary records and hash-bound raw capture are preserved privately under
`whole-ro-boot-20261202/`, in the `reader-return-*` and `reseat-review-*` files.
The SD stayed in the reader throughout the verification and shutdown.

The independent assessment permits one monitored, USB-only cold start after
the owner reseats this exact card and confirms it is fitted and hands are clear.
That attempt tests boot selection after reseating. If recovery loads, its actual
image bindings and media protections must pass before backup export. If boot
selection fails again, record the outcome and reassess the recovery route.
Existing release evidence and cumulative allowances remain bound to their
original records.

## Card returned; reader host unreachable — 2026-12-03

Owner confirms the new SD is in Beelink's reader. The planned read-only exact
identity/inactivity and complete-prefix comparison could not start: Beelink SSH
returned `No route to host`. One bounded network diagnosis confirmed DNS resolution
and a local route but no ping response; the native ARM host's SSH was also
unreachable, so no reader check through that host was possible. This does not
establish that Beelink was tested from the ARM host. Private receipt is
`whole-ro-boot-20261202/reader-reachability-20261203.json` in the existing phase.

No card, printer or host configuration mutation, power operation or new boot was
attempted. Last measured PSU/USB hold-off remains the December2 observation;
current power is unobservable while the control host is unavailable. Owner is
asked to check Beelink's network availability or provide a changed address,
leaving the new card in its reader. Resume only the read-only card check after
connectivity returns; no rewrite/retry is justified yet. Source checkpoint,
artifacts, prior attempts and existing cumulative allowances remain unchanged.

## Attempted replacement SD boot selected original eMMC — 2026-12-02 02:46 UTC

This physical execution entry supersedes the earlier source-checkpoint's pending
card-return state; historical validation bindings remain unchanged. Owner
confirmed fitted/hands clear. Fresh PSU OFF, bridge absent, exact relay identity,
card absent from reader and successful0f write/postcheck receipts admitted one
USB restoration at02:46:48 with receive-only capture already active.

The intended SD loader did not run. SPL reported boot from MMC2; actual U-Boot
model/controller enumeration, redundant environment read/write and RAUC slotB
selection identify the existing eMMC path. Linux root is original slotB's
PARTUUID, without either recovery manifest binding; printing-service masks remain.
Repeated Linux `mmc1` card busy/-110 errors are retained, but that Linux index's
physical controller was not established from the scoped primary source. No
recovery preparation, export, installation, firmware, motion or heater operation
was attempted. Normal boot saved environment and mounted writable data; no claim
that it performed zero persistent writes.

One ordinary power-key shutdown reached all-filesystems-unmounted, all swaps/
loops/MD/DM detached and `reboot: Power down` at02:49:41. Only then one reviewed
USB hold-off at02:50:56; five samples show bridge absent/relay present and PSU
OFF. Capture is stopped; raw70,320bytes SHA256
`694e4dda8f7b4b8e03572d63d96f961c627d6bffe80b860947da9a7505cce888`
and action receipts are preserved privately under `whole-ro-boot-20261202/`.

A bounded source-only project_researcher comparison validates both generated
loaders' eGON magic,40,960-byte SPL length and stamped checksum. Their SPL regions
are byte-identical, SHA256 `a5d0d304fa15dcc60eb643b5f8ae5a2beafc77bc4e1f1117a4b1dc75572911c7`;
the complete loaders differ only in the expected boot-script hash text. Thus no
recovery initramfs/source failure was demonstrated; on-card bytes/readability
after power cycling remain unobserved. [Sanitized result](../features/supported-release-candidate/sd-boot-selection-20261202.json)
distinguishes those facts from an unknown physical cause. No source rebuild or
boot/configuration repair was attempted.

Owner return of only the new card to Beelink is requested. Next is fresh exact
identity/inactivity and complete-prefix read-only hash comparison against the
intended image before any rewrite or reviewed retry. Old tested rescue stays
aside, backup USB stays in the printer. Existing33,000seconds/237.25GiB native
and8,400seconds/1.8125GiB source ceilings, previous attempts and outputs remain
carried; this boot's900seconds/64MiB suballocation is within them, no reset or
deletion credit. C1–C5 remains a source checkpoint; actual new-SD recovery,
complete backup, installation and the full release remain unproven.

## Whole-medium source repair and verified replacement card — 2026-12-02

Source `0f5b86dd481b04a13b602f29abd4ee9e51fc2bc0` adds canonical parent topology/
device identity checks, then sets and checks whole-medium and partition RO before
the recovery mount. Runtime provider protection remains unchanged. Exactly this
selector and three test files differ from9eba executable/test inputs. Fresh119
source checks pass: board12, SD host8, media35, recovery image39, preparation13,
supported composition12. Original failures and corrected invocations remain
preserved; worker results are explicitly transcribed tool evidence, not raw logs.
Unchanged prior source/rendered/native evidence retains its original identities.

Native fresh assembly211.836s, derive35.993s, build222.141s and payload4.757s
complete with source preserved. Anonymous corresponding project-source and
filesystem checks pass. Complete unchanged measured policy and all installed
provider inputs match the new envelope/provider bindings. Root image SHA256 is
`4c9b5f263cd6adea1b9c2285589313d3b82318d9f269bf8691b238c3737315f8`;
production initrd is `32d9a58a780c31924352874cf3f1d95bb7c4b68ae3ddf31ea82476e9b82da3a1`.

Native KVM reports enabled/present true, initial writable disk whole/partition
RO0/0 and post-selector1/1, verified compressed userspace and unchanged guest
disk in11.800s. Initial fixture setup found the production H616 kernel lacks
Virtio; the corrected fixture uses the already pinned Debian6.12 VM kernel and
module closure, with driver loading/flag observations only. This is a component
check, not actual H616 or export/service qualification. The physical initrd is
separately extracted and compared byte-for-byte with the uninstrumented source
gate; no VM markers enter the card.

Full SD assembly/readback19.076s binds source0f5b86d and image
`213e6c77a59d1788aa48ccd8896b6689cb46726b2f5e4a95e0a1fc80f3dbd37d`.
Kernel, DTB, BL31, SD-only loader configuration, DRAM/rail settings remain exact
reviewed inputs. All GPT/SPL/root/FAT payloads, zero eMMC environment regions and
both kernel-manifest bindings pass readback. Beelink staging is root0600 and
matches the full image. Changed-image independent assessment passes with the
existing source/target/recovery, actual admission, backup completeness and safe
shutdown conditions; no installation, MCU, heat, motion or release coverage.

One exact new-card738,197,504-byte prefix write passed in73.888s at00:58:11UTC.
Direct readback matches every byte; no tail write, resize or repair. Exact card,
geometry, UUID, mount/swap/holder/open-user and postcheck guards pass. PSU OFF and
printer bridge absent/relay present were rechecked. Owner has been asked to fit
this card and confirm hands clear; actual0f5b86d boot/export/install remain open.
Original private receipts are in the phase `fixed-boot-20261202/` and Beelink's
`whole-ro-card-0f5b86d/`; prior evidence and images remain distinct.

Native allowance adds1,800seconds/8GiB for this build/fixture/assembly/staging/
guarded-write continuation, taking ceilings to33,000seconds/237.25GiB; source
remains8,400seconds/1.8125GiB. Prior light-test suballocations and all failed
attempts/output remain charged. Four generated c696 intermediate roots were
retired after full checks of retained completed normal/recovery images and OTA;
every top-level manifest/log was copied and hash-checked first. No completed
image/bundle or historical evidence was removed, and no deletion credit claimed.

## Owner power-control checks — 2026-12-02

The owner requested independent USB host-power and main-PSU light/fan checks.
After separately assessed one-packet USB restoration with PSU OFF, the printer
bridge appeared and the owner confirmed the host power light. The existing eMMC
boot stopped at SPL DRAM final size validation before Linux; no boot repair was
attempted. The explicit failure/hang and bounded static capture were preserved.

Before USB removal, the owner requested PSU ON. The pending USB-OFF action had
not executed and was superseded. A separate assessment admitted one bounded
PSU ON/OFF test with USB retained, fresh utility/target/status checks, receive-only
capture and OFF cleanup ready. Separate plug status reads confirmed ON at
00:40:23 and OFF at00:41:53 after the90-second observation window. Owner confirmed
“PSU fan running; host LEDs on”. The actual utility SHA256 is
`512ae106d30cf572f65eb400fd8955a27c2937bf9179f3090cfd2fd933f2acea`.

Healthy RX capture was ready before the PSU cycle and observed no further UART
bytes or port errors. The post-cycle independent assessment distinguished its
continued-pre-OS-halt inference from a newly observed Linux shutdown. Fresh
guards then admitted one USB hold-off at00:43:47, followed by five bridge-absent/
relay-present samples and PSU OFF. No heater/motor/MCU, wiring, configuration,
storage or boot-repair commands were issued. Actual eMMC binary identity and
fresh MCU electrical-output safety were not measured by these light checks.

[Sanitized power-control evidence](../features/supported-release-candidate/power-control-evidence-20261202.json)
records scope, the restore wrapper's final metadata-save failure and its read-only
reconciliation without action retry, independent assessments and owner observations.
Original receipts/console are private under `host-light-test-20261202/`; native
recovery builds continued independently. These checks establish power-control/
fan/LED observations, not boot, thermal, printing or release qualification.
The new SD remains in Beelink's reader; old rescue remains aside.

## Actual corrected SD boot and protected refusal — 2026-12-02

Owner confirmed the verified card fitted and hands clear. Fresh PSU OFF, exact
HW-667 relay identity, absent printer bridge/card reader and successful prior
write/postcheck receipts admitted the single reviewed USB restoration at
00:13:30 UTC. The receive-only collector was active beforehand. Actual kernel
command line matches both expected envelope/provider hashes, with no debug
argument; independent compressed userspace verification passed.

Preparation protected the source eMMC whole device and data partition and mounted
ext4 `ro,noload,nosuid,nodev,noexec`. Its final provider snapshot then refused:
**Recovery root requires premounted read-only partition AND whole medium**.
It cleaned up the source/destination mounts. No export or installation was
requested; no live policy edit, manual mount or bypass was attempted.

The public `recovery` login now succeeds on the actual host. Visual read-only
checks establish UID/GID1000, HOME `/run/recovery-user`, owned UID1000/mode0700;
the original API/login/home fixes therefore have actual evidence. A separate
read-only sysfs observation establishes recovery whole SD RO=0 and partition
RO=1; root is `/dev/mmcblk2p2 ext4 ro,relatime,norecovery`. This confirms the source
diagnosis: the shared initramfs selector protects only the partition, while the
provider correctly demands both. Preserve the protection and fix the selector.

One ordinary HID power-key shutdown completed at 00:16:35 UTC: all filesystems
unmounted, swaps deactivated, final sync and `reboot: Power down` observed.
The read-only userspace loop remained attached at shutdown; no claim that every
loop detached. Only after that evidence did the reviewed relay hold USB power off
at 00:16:51 UTC. Five samples found bridge absent/relay present, and PSU stayed
OFF. Capture was stopped, inactive/dead, MainPID0/ExecMainStatus0. Console70,680
bytes, SHA256 `910c1a8bd9367bb03edfd022bcfe35f8367694dbca29c23ffcf990226ed89c46`.

[Sanitized result](../features/supported-release-candidate/sd-whole-medium-failure-20261202.json)
binds the source/image, observations and limitations. Original console, inspected
screenshots and process/action receipts remain private in the existing phase's
`fixed-boot-20261202/`. A fresh project_researcher with omitted effort (configured
low, effective unobserved) traced only source; no hardware delegation occurred.
The same supported-candidate task is reopened, preserving its historical source
validation and carrying previous run/allowances forward. Current ceilings are
native31,200seconds/229.25GiB and source8,400seconds/1.8125GiB; the added boot
continuation is1,800seconds/256MiB and source repair1,200seconds/64MiB. No deletion
credit. New SD return to Beelink's reader is requested; old rescue remains aside,
backup USB remains in printer. Replacement build/write/boot needs changed-image
assessment and fresh guards. Actual export, preservation, installation and the
full supported-release goal remain incomplete.

## Corrected SD written and verified — 2026-11-30 22:45 UTC

The owner confirmed the new card was in Beelink's reader. Fresh checks found
PSU OFF, relay present and printer USB bridge absent. Exact reader CID hash
`599fd94c2cf7c3604aad8f72f28cbc9b48edf0e88016be0658a8b61f603a1ce3`,
15,931,539,456-byte capacity, both partition geometries/UUIDs, no mounts, swap,
holders or open users, and the local/staged image hashes matched the existing
reviewed operation. The unchanged writer hash remains `e78131a7…6ac2fdb`.

One corrected-image prefix write succeeded in 72.869 seconds. All **738,197,504
bytes** passed direct readback against
`acc875e91bddd7e1f4dcf7a112adfba45db18b903a572f02f0fef7cca82aa212`.
The tail was untouched; no repair or resize occurred. Postcheck passed exact
partition geometry/UUIDs, card identity and absence of mounts, holders, slaves
and open users. The card can be removed. PSU remains OFF; no boot, login, export,
eMMC installation, MCU operation, motion or heat occurred.

The prior exact changed-image assessment is reused with its conditions intact;
image, writer, target and operation boundaries are unchanged. Owner write authority
was already recorded. The additional bounded write continuation is 300 process-
seconds/1 GiB, taking cumulative native ceilings to **29,400 seconds/229 GiB**;
source remains 7,200 seconds/1.75 GiB. Every prior attempt/output remains charged
without deletion credit. Two preliminary status invocations failed on private-path
permissions and inherited HOME respectively, before the write; ordinary-user
power status and root-only card checks corrected the invocation, with no credential
inspection or host configuration change.

Private allocation/result are `fixed-card-write-allocation-20261130.json` and
`fixed-card-write-result-20261130.json` in the existing phase directory. Original
precheck, execution, write and postcheck receipts remain under Beelink's reviewed
staging directory; writer exit status is zero and no process remains active.
The owner has been asked to fit only this newly written card in the printer host
slot, retain the old tested rescue aside and leave the backup USB in the printer.
Fresh fitted/hands-clear confirmation and receive-only capture are required before
the single reviewed USB host-power restoration. Actual preparation/login/export
and all subsequent physical release criteria remain unproven.

## Resumption and backup-copy preparation, 2026-11-30

The native goal was explicitly resumed with its full release objective intact.
Read-only reconciliation found the expected new SD absent from Beelink, PSU OFF,
printer bridge absent and relay present. The corrected-image write and postcheck
receipts are absent. Fresh complete local and staged-image hashes still equal
`acc875e91bddd7e1f4dcf7a112adfba45db18b903a572f02f0fef7cca82aa212`.
No write, power restoration or printer operation was attempted on this resumption.
The previous turn made source/build/evidence progress; this is not a presumed live
process wait. Earlier capture jobs remain historical, not proof of a running job.

Concrete private copy destinations are now prepared: Beelink
`/var/tmp/sv08-release-20261119/original-backup-copies` (root 0700, local ext4,
5,662,425,088 bytes free) and Codex
`~/.sv08-release-20261117/first-export-20261120/original-backup-copies` (drew 0700,
local ext4, 3,511,545,856 bytes free). Both are empty. The complete original archive
must first finish and verify on the actual USB; after ordinary shutdown/unmount
and USB hold-off the owner can transfer that USB for read-only copying. Bind its
actual archive name/hash, exact USB identity and live size before copy. Unique
private 0600 destination files require full hash/size readback after durable flush;
no private archive contents or keys enter public evidence.

Initial copy allocation is up to 1 GiB per copy, reserving 1 GiB free on each host;
recheck both capacities, FAT/file limits and the existing cumulative allowance
before export. This is an execution allocation, not a data-exclusion policy. If
complete required data exceeds it, provision suitable capacity/allowance first;
never omit data to make a backup fit. No backup or preservation result is claimed.
Private plan is `original-backup-copy-plan.json` in the existing phase directory.

The offline source/evidence continuation also reconciles the owned current-goals
handoff with actual state. Runtime code remains 9eba1cd; documentation checkpoints
are separate from the built image identity. The 77 previously bound input hashes were
checked: exactly 4 source/test files changed before the new evidence update, and
all 4 are covered by 135 passed affected/related checks plus native construction,
public project-source qualification and full SD readbacks. Old rendered/PAM/
activation evidence is reused only for matching inputs; old receipts/hashes and
failed attempts remain preserved. The existing task/run and C1–C5 scope are
unchanged. The full goal still needs the physical and publication phases above.

This reconciliation/source-closure suballowance is 300 process-seconds/16 MiB inside
the existing source 7,200 seconds/1.75 GiB ceiling. Native ceiling remains 23,400 seconds/
190 GiB; all previous outputs/attempts remain charged with no deletion credit.
No image rebuild, tool install, unrelated work interruption or new spending.


## Affected internal recovery preparation — 2026-11-30

The owner card transfer remains pending. The internal recovery artifact also
contains the pre-fix API/login code, so preparing that affected component is a
useful remaining autonomous release step. Native inspection found the existing
clean 9eba1cd checkout, matching verified base/SD receipts and source manifests,
with 5,250,342,912 bytes free in the assigned workspace. No replacement internal
root/build exists. No full normal image or unchanged base/package bootstrap is
needed for this step.

A 600 process-second/3 GiB primary suballowance within the existing 23,400 seconds/
190 GiB ceiling covers internal-board derivation/build and read-only source/byte
checks. Conservative current charge estimate is 21,600 seconds/184 GiB; all prior
outputs/attempts remain carried, with no deletion credit. Reuse compressed usr
only if the builder's exact source-inventory check passes; otherwise a fresh
compression is charged. Original c696 artifacts remain preserved and no new
artifact is qualified or installed by this preparation. Printer state is unchanged.


Internal derivation and build completed with exit 0 in 34.919 and 14.531 seconds
respectively (65.643 seconds including source and byte checks). The exact source
inventory permitted compressed `/usr` reuse. Parent and source inventories were
preserved; the 512 MiB image passed full hash readback:
`799d39a5106e42fff9b084d35144938d20c1a752e523db86b9e54b147d14570c`.
All five filesystem-check passes were inspected in the private staging mount;
an initial read outside that mount could not see the workspace and made no changes.
Anonymous immutable project-source qualification passed for 9eba1cd. Receipt:
`internal-recovery-result-20261130.json` in the private phase directory, mirrored
from the native runner's `logs/internal-9eba1cd-20261130.json`. This is an offline
component result, with no physical write, boot or release qualification. It does
not replace the c696 provenance of the existing composed normal image or OTA.

All four refreshed PR39 workflows now pass at 5a77f51; installed Cockpit run
46373877124 finished successfully. The owner subsequently reported “card fitted;
hands clear”. Fresh Beelink observation still finds the expected reader device
absent, PSU OFF, printer bridge absent and relay present. Both corrected-card
write/postwrite receipts remain absent. Card location is therefore being clarified;
no printer boot is attempted with an unverified image. The corrected image still
needs its reviewed write/readback in the reader before the next fitted-card boot.


## Final candidate source convergence — 2026-11-30

The remaining image has an affected normal-runtime input and must bind the same
corrected source as internal recovery. Source-only research by the named
`project_researcher` (effort omitted/default low; effective settings not measured
in this phase) confirmed the existing metadata-preserving copied-root refresh,
public-source/UI stage, finalization and six-partition composition route. The
old normal root/artifacts remain unchanged. No package/bootstrap/kernel rebuild
is needed. Exact-source, clean-owner, commissioning and storage guards remain.

A bounded continuation adds 1,800 process-seconds and 24 GiB generated output,
carrying the native ceilings from 23,400 seconds/190 GiB to 25,200 seconds/214 GiB.
Conservative charge before this continuation is 22,200 seconds/187 GiB, including
all of the prior internal-component suballowance. All attempts and generated
outputs carry forward without deletion credit. Source allowance stays unchanged.
The native executable workspace has 3,613,208,576 bytes free and the assigned
outer data filesystem 171,555,098,624. A new approximately 1.5 GB normal derivative
fits the former; final image/inspection outputs use a data-only private bind
beneath repository `build/` backed by the latter. No work-path guard, symlink
restriction or global mount is changed. Prior artifacts remain available.

This allocation covers refresh, composition, full byte/capacity/source and
selected-software checks only. No OTA signing, media write, printer boot,
installation, MCU operation or physical release qualification is included.
Private allocation: `normal-convergence-allocation-20261130.json` in the phase.


The final-candidate source convergence completed successfully. All four phases
passed: normal refresh 41.891 s, composition 93.425 s, byte/capacity readback
17.394 s and selected-software qualification 174.658 s; full orchestration
337.199 s. The actual 7,818,182,656-byte A/B image SHA256 is
`ab23df488d56d691780480430eac7c88a9671cdf1d9355c3926cacc7270c7d18`.
All six partition extents, SPL and both environment copies matched; source roots and prior artifacts were preserved. The normal root's
clean-owner/identity and inactive physical-service guards passed.

Actual-image, anonymous immutable public project-source and selected installed
software notice checks passed against source 9eba1cd. Full third-party
corresponding-source/boot-data obligations, physical recovery/install/printing
and full-image reproducibility are not established by those checks. No release
or physical success is inferred. Existing OTA remains the earlier c696 artifact.

The final output is retained on the native runner at
`outputs/normal-convergence-9eba1cd/` under the assigned task root. It is exposed
under repository `build/release-9eba1cd/` only during the private bind mount; the
mount was removed after completion. The workspace size and host tools were unchanged.
Observed persistent logical generation is 16,037,804,013 bytes of composition and
evidence plus 1,438,890,620 bytes of normal derivative; transient output remains
charged under the 24 GiB allocation. The private phase now holds
`normal-convergence-result-20261130.json`, mirroring the native log receipt.
All phase logs and their hashes remain preserved, as does the completed process
handle (unified exec 9595, exit 0). No printer operation was attempted.


## Matching LAN-update preparation — 2026-11-30

The composed normal/internal recovery candidate now binds 9eba1cd, while the old
signed revision5 update still binds c696. Prepare one matching revision6 update
(`0.1.0-supported-candidate.3`) using the existing signing identity and established
copied-root/payload/sign/stream-readback path. Prior normal and update artifacts
remain preserved. No private signing material is read into evidence.

An additional bounded 1,200 process-seconds/8 GiB carries native ceilings from
25,200 seconds/214 GiB to 26,400 seconds/222 GiB. Conservative preceding charge is
24,000 seconds/211 GiB, fully reserving the earlier normal-convergence allowance;
no deletion credit or reset of attempts. The existing executable workspace has
2,110,582,784 bytes free, with 159,789,047,808 bytes on assigned outer data storage.
The approximately 1.5 GB copied update root fits the executable workspace; raw
payloads, signing scratch and bundle use a private data-only mount under `build/`
backed by outer storage. Stop on failed capacity/source/owner/signature checks.

This allocation covers offline construction, signing and trusted/full-stream
payload inspection only. It does not cover serving or installing the update,
printer operations, physical verity installation or release publication.
Private allocation: `update6-allocation-20261130.json` in the existing phase.


Matching revision6 update preparation completed with exit 0 in all four phases:
root 48.733 s, filesystems 19.213 s, signing 165.303 s and stream readback 7.167 s
(241.235 s orchestration). The private bundle is 545,130,926 bytes, SHA256
`dfb1817edf36f9e212363581122469ded7c11207c4ae435fb4b70fca515f7df8`. The existing signer is trusted; full rootfs and boot
streams match their authenticated manifest hashes. The inner release is source
9eba1cd/revision6 with matching Klipper/MCU recommendation metadata. Parent and
update source roots and prior bundles are preserved. No LAN serving, installation,
verity installation, printer operation or release qualification is claimed.
Private receipt is `update6-result-20261130.json`; native outputs are
`outputs/update6-9eba1cd/` in the existing task root. Observed persistent logical
output is 2,942,674,271 bytes plus 1,439,112,647 bytes of copied update root;
transient generation remains charged under the 8 GiB allowance.

A separate source-only publication inspection confirmed the selected-software
pass is not a complete third-party source offer. Exact-artifact reconciliation
is proceeding using the retained installed-package inventory and authenticated
Debian indexes, with a 300 process-second/32 MiB metadata suballowance and a
600 second/256 MiB index-fetch/stream-decode continuation inside the existing
26,400 seconds/222 GiB ceilings. All three retained binary indexes match recorded
hashes. The two prior source-index pins and a non-free-firmware index pinned by
the exact previously signature-verified InRelease bytes passed full hash checks.
No source archives have been downloaded by this step.

The first index pass stopped on Debian main/security duplicate records whose
SHA256, size and source identity agree but path/descriptive metadata differ. One
diagnosed repair preserves both origins and compares exact content/source pins;
its failed log remains. The repaired index pass mapped 338 source versions for
507 reported binary identities, identifying 1,088 unique source files totalling
1,634,154,137 bytes. These are references, not retrieved-source or distribution
permission claims. Version strings for three reported packages include later
Conffiles continuations, so these provisional counts need corrected inspection.

The demonstrated empty-control-field parsing defect is now scoped in
`release-inventory-control-fields`, with a separate owned source worktree. Its
corrected offline tool must reissue truthful metadata and preserve all original
reports and the image's producer identity; it does not require rebuilding images.
The new regression fails on the original parser; 15 image-inventory checks and
12 release-preparation checks pass, with the retained-supplier-archive test skipped
because its optional local input is absent. Actual selected-software acceptance
is being rerun against the retained final image on native ARM, including independent
read-only dpkg-query comparison. This 300 second/128 MiB native suballowance stays
inside 26,400 seconds/222 GiB. Tool source is 8cce4ac, artifact producer is 9eba1cd.
Neither an inventory pass nor a software-source pass substitutes for physical
installation, backup, commissioning, print/update/recovery or publication acceptance.


Corrected-tool native acceptance completed in 206.288 seconds. All installed
identities match independent dpkg-query on read-only actual software partitions:
513/513 normal A, 513/513 normal B and 287/287 recovery. Exactly seven version rows
changed for three package names; all other report fields and the image SHA256
are unchanged. Full actual selected-software/public-source/notice preparation
passes with the corrected inspector. Original reports are preserved. Private
receipt: `inventory-parser-native-result-20261130.json`; public source-fix evidence
is in `docs/features/release-inventory-control-fields/` on its owned branch.


The corrected inventory reconciliation reuses the same verified source indexes
without new downloads. It maps 510 of 518 actual binary identities to 339 Debian
source versions, with no unresolved indexed source version. Eight custom builds
require their existing project/upstream build pins. The Debian references identify
1,090 unique source files totalling 1,634,293,652 bytes. Source references are not
yet source-byte retrieval or distribution-permission evidence. The original
provisional report is retained; corrected private copy is
`source-accounting-corrected-20261130.json`.

The parser source fix is published in PR40 at 37e3488, with all native/fixture
acceptance recorded. Its source task is validated, not owner-merged. The wrong
initial test filename remains in the original task declaration; the actual
`tests/test_prepare_release.py` file is hash-bound in the submitted evidence.
No authorization/evidence hashes were silently refreshed.

A necessary source-byte intake now adds a bounded 1,800 process-seconds/2 GiB,
carrying native ceilings from 26,400 seconds/222 GiB to 28,200 seconds/224 GiB.
All preceding attempts and outputs carry forward without deletion credit. Assigned
native data storage has 157,286,379,520 bytes free; nothing large is copied to Codex.
Fetch at most four files concurrently from the exact authenticated HTTPS pins,
validate length/SHA256, fsync and full disk readback, then retain a source-indexed
receipt. First failure stops new requests and preserves partials. This covers
source files only: no extraction, source execution, host install, printer change,
LAN serving or public release. Private allocation is
`debian-source-intake-allocation-20261130.json` in the existing phase directory.


The source-only custom-component trace found existing exact source/build pins for
all eight custom binaries and the selected SPL/FIT/slot/recovery payloads. It did
not claim archives were present or permissions fully audited. Prepare canonical
kernel/radio/RAUC/U-Boot/TF-A/project archives and depth-one upstream Git sources
for the four apps and Armbian. Verify the accepted commits and Armbian's 774 exact
input files, two board patches, notices and source/build records; no source build
or execution is needed. This adds a bounded 900 process-seconds/1 GiB, taking
native ceilings to 29,100 seconds/225 GiB, carrying all old attempts/output with
no deletion credit. Archive intake is capped at512MiB and Git fetch output at80MiB
per file with five small depth-one repositories; stop on real overrun/failure.
Private allocation: `custom-source-intake-allocation-20261130.json`. No host-global
configuration, credential inspection, printer operation or public release.


## Source material packet and current physical dependency — 2026-11-30

All 1,090 Debian source files (339 source versions, 1,634,293,652 bytes) completed
HTTPS intake with exact length/SHA256 and full disk readback in 513.714 seconds,
without retries or failed files. Nothing was extracted or executed. The custom
source stage retained exact kernel/U-Boot/TF-A/RAUC/project archives and five
pinned shallow upstream repositories. Its final radio fetch initially used a
GitHub API serialization that differed from the accepted canonical archive. A
single codeload-URL repair matched the original 2,469,740-byte/c56e850 source pin;
original bad bytes, receipt and attempt remain. All 774 Armbian input files and
two boot board patches match. Do not reset these attempts or generation counts.

All 49 exact PyPI source releases (58,971,635 bytes) were hash/readback verified;
PKG-INFO names/versions match the selected wheels. This exposed an old input
association claiming MarkupSafe 3.0.3 while pointing to an actual 1.1.1 source archive.
The new corresponding-source input fixes that row and supplies exact source
archives for all 49 wheels. Original inputs remain unchanged; actual already-built
wheel bytes, dependency locks, app payloads and source-build evidence are unchanged.
The corrected input SHA256 is
`d94535d4944da615d9bba67576515001e08e8611381d8ea996d6621cd8b08694`.
Exact gcodeviewer 3.7.18 source c0dad3b was fetched/checked, tied to the selected
supplier integrity. No package/source code was executed.

The sdbus wheel's static linkage prompted a bounded source trace: the release
recipe at cf211a7 documents systemd 255.22 and unversioned Debian 11 libcap-dev.
The exact systemd source commit 356c543, upstream sdbus source/patches and available
Debian 11 libcap 2.44-1+deb11u1 source material are retained. That is documented supplier
association, not a measurement of the embedded libcap patch level or a supplier
wheel reproduction. The source descriptor signature was not independently
verified; HTTPS/descriptor file hashes were checked. Initial libcap helper syntax
failed before any remote mutation and was corrected. Preserve these limits; do
not invent a universal legal-compliance/source-to-binary reproduction pass.

Full actual-image/source/selected-notice preparation reran successfully with the
changed input in 182.724 seconds. Corrected image inventory and actual image SHA256
remain unchanged. Notice export then copied 910 unique unmodified texts totalling
8,094,003 bytes: all actual dpkg/common-license texts from all three roots, wheel/
npm notices, approved supplementary/standard terms and collected source notices.
No package copyright was missing in the actual software roots.

The source-only review tar is 2,069,923,840 bytes, SHA256
`a0a19078bf28eb515ab4e55f02ca0a1dacd06f71a0208dcca95185abd7c87f06`.
All 2,168 entries were fully read back against the manifest. Its nine exported
shallow Git repositories pass fsck; five actual project/app checkouts are clean at
their exact pins. This additional format check generated 420,515,982 bytes of
explicit disposable clones, still charged. A small non-secret build-input
companion is 122,880 bytes, SHA256
`be276f4167972b924a6f36d571dcdb334fc1d226c8c3c7b761ad367d427cb1d0`;
all 11 files pass byte readback. It includes exact normal/recovery/update profiles/
manifests, protocol dictionary and PUBLIC signing certificates. No private key,
owner identity, original archive, printer data or task-root recursion is included.
The measured original-data export SD profile is private development preservation
input, not a distributed normal/recovery source input. Both archives remain
private/unreleased; none establishes physical or overall release qualification.

Source packaging adds 3 GiB generated output within the unused existing process
allowance, taking current ceilings to 29,100 process-seconds/228 GiB native; source
ceiling stays 7,200 seconds/1.75 GiB. Prior/quarantined/failed outputs and all attempts
carry without deletion credit. Large archives stay on the assigned ARM storage;
only receipts/logs are mirrored on Codex. The first packager heredoc failed local
syntax before creating a file or launching a remote action; the corrected helper
was syntax checked before execution. All bounded native process handles are now
terminal; never restart them from a stale lock/log. Private phase holds source/
notice/package results and all allocation files. Native source material is under
`outputs/corresponding-source-package-9eba1cd/` in the existing task root.

PR40 is mergeable and both applicable checks pass at 37e3488: package/release
46380536661 and agent-workflow 46380536717. Its source task remains validated,
awaiting owner integration. PR39 remains the separate supported-candidate review.
No PR was merged. The printer remains PSU OFF/bridge absent/relay present; fresh
reader observation again found no new SD. No corrected SD write receipt, boot,
actual login/export, preserved original archive or eMMC installation exists.
The same card dependency has persisted through the internal-component, normal
composition and source/OTA preparation continuations. Remaining install,
commissioning/printing/peripheral and final actual LAN-update/recovery/publication
steps depend on that physical route. Current next owner task remains moving only
the new SD to Beelink, keeping the tested rescue aside and USB in the printer.

After archive/readback and exported-Git acceptance, only the regenerable
`exported-git-check` clone tree (420,515,982 logical bytes) was retired. Source
archives, the complete source packet, public build-input companion and all
receipts remain. This cleanup grants no deletion credit to cumulative generation.
