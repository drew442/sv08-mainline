# Preserve Debian control-field boundaries in release inventory

The active first-supported-release goal in `docs/remaining-work-plan.md` requires
exact artifact/source accounting. Native reconciliation of the retained 9eba1cd
image found three package Version values contaminated by following Conffiles
continuations: the parser recognises only headers containing colon-space and
misses an empty `Conffiles:` header. Correct this offline inspection defect.

Use the existing parser and release-preparation path. Preserve artifacts, original
reports, source identities and every read-only/mount/notice guard. No runtime,
printer, image rebuild, new license policy or public release operation is included.
A corrected inspection tool has its own source identity; it must not relabel the
retained image's producer revision.

Acceptance:

- `parser`: Empty Debian control fields own their continuations; package version,
  architecture and source remain exact. A regression reproduces the actual ordering.
- `artifact`: Inspect the retained exact image with the corrected tool, compare all
  installed identities to dpkg-query on the read-only software roots, and preserve
  the artifact hash and original failed/incorrect reports. Tool and image source
  identities remain distinct.
- `regression`: Existing image-inventory and release-preparation checks pass; changed
  actual report fields are explained. No physical or overall release pass is claimed.
