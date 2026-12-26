# M2.3 remediation patch

This gzip-compressed unified patch contains the ten upstream file changes integrated in the Atlas controlled copy.

- Repository: aicodedecode/awesome-muse-skills
- Required base commit: 89322ddad41ddfe4ddcf2df9f62d092cd41b3fce
- Artifact: atlas-m2.3-remediation.patch.gz
- Validation: the uncompressed patch passed git apply --check against the pinned upstream submodule.

From the Atlas repository root, extract the patch:

    python -c "import gzip,pathlib; p=pathlib.Path('patches/m2.3/atlas-m2.3-remediation.patch.gz'); pathlib.Path('patches/m2.3/atlas-m2.3-remediation.patch').write_bytes(gzip.decompress(p.read_bytes()))"

Then validate and apply it to a clean checkout of the exact upstream commit:

    git -C Muse/catalog/awesome-muse-skills apply --check ../../../patches/m2.3/atlas-m2.3-remediation.patch
    git -C Muse/catalog/awesome-muse-skills apply ../../../patches/m2.3/atlas-m2.3-remediation.patch

Atlas has not applied this patch to the original submodule. The controlled copy is the integrated result. The patch does not build or provision the Docker sandbox image. Review each per-skill license before redistribution.
