# Empty Debian control fields: delivery evidence

The actual candidate inventory appended Conffiles continuation lines to package
versions when a control header had no value. The inspector now recognises a header
at its first colon. Package selection, notices, duplicate checks and read-only
mount protections are unchanged.

The new regression fails with the old parser. All 15 image-inventory checks and
12 of 13 release-preparation checks pass; the optional retained supplier-archive
case is skipped locally. Actual native selected-software preparation passes with
its retained exact inputs, including the standard-terms export.

On the unchanged 7,818,182,656-byte R image, independent dpkg-query comparisons
match all installed identities in normal A (513), normal B (513) and recovery
(287). Exactly seven package-version report rows changed: debian-archive-keyring,
libaudit-common and libsemanage-common across the affected roots. Every other
report field and the artifact hash remain unchanged. Original reports survive.

Tool source 8cce4ac and artifact producer 9eba1cd remain distinct. No runtime/image
rebuild, printer operation or public binary release occurred. This does not close
third-party source/distribution accounting or physical release acceptance. The
[native receipt](native-evidence.json) records exact identities/hashes and the
[check summary](evidence.json) records commands, skips, failed control and limits.
Named implementer effort was omitted/default low; effective runtime settings and
savings were not measured. This is self-validation, not independent review.
