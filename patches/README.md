# Upstream remediation patches

This folder contains minimal, reviewable patches against the pinned upstream submodule revision.

## M2.2 syntax fixes

File: patches/upstream/m2.2-syntax-fixes.patch

Targets:
- ui-design-system/scripts/design_token_generator.py — repairs a split color string.
- brenda-database/scripts/brenda_queries.py — repairs an invalid conditional expression.

The patch is intentionally not auto-applied. The upstream submodule remains pinned and unmodified so the exact third-party snapshot and its provenance remain reproducible.

From the Atlas repository root, validate the patch:

    git -C Muse/catalog/awesome-muse-skills apply --check ../../../patches/upstream/m2.2-syntax-fixes.patch

To apply it locally after an explicit review:

    git -C Muse/catalog/awesome-muse-skills apply ../../../patches/upstream/m2.2-syntax-fixes.patch

Applying changes the submodule working tree. It does not publish changes to the upstream project. Do not commit a changed submodule pointer unless the modified submodule commit is published to a repository you control and the provenance/license review is complete.

See Muse/catalog/classification/m2.2/m2.2-manual-review.md for the two HIGH-risk execution findings and MEDIUM hardening items.
