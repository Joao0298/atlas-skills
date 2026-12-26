# Upstream catalog snapshot

- Repository: https://github.com/aicodedecode/awesome-muse-skills
- Pinned commit: 89322ddad41ddfe4ddcf2df9f62d092cd41b3fce
- Snapshot checked: 2026-12-26
- Integration: Git submodule at Muse/catalog/awesome-muse-skills

## Verified inventory

The complete Git tree was inspected and the source repository was cloned locally. The recursive tree was not truncated.

| Collection | Manifest records | Actual SKILL.md files |
|---|---:|---:|
| Original skills/ | 907 | 907 |
| Curated skills-imported/ | 2,560 | 2,593 |
| Total | 3,467 | 3,500 |

The 33 additional imported files are nested platform or component variants that are present in the Git tree but absent from skills-imported.json. There are also 96 skill names shared by the original and imported manifests. The original folder structure is preserved; nothing was flattened or silently deduplicated.

The upstream README and manifests advertise 2,560 curated imports / 3,467 total skills. The checked-out tree contains 2,593 imported SKILL.md files / 3,500 total. Atlas reports the measured tree count separately rather than rewriting the upstream source metadata.

## License and reuse caveats

The upstream skills.json identifies the 907 original skills as MIT. In skills-imported.json, 1,562 of the 2,560 records have no license value in the manifest; other records include MIT, Apache-2.0, MIT-0, CC-BY-4.0, ISC, MPL-2.0, references to separate license files, and some explicitly proprietary terms. A missing manifest value does not prove that a skill is unlicensed, but it does mean the terms must be checked at the original source before reuse.

For that reason, Atlas links the upstream repository as a pinned submodule instead of copying all third-party text into Atlas-authored files or applying Atlas's root license to it. Keep per-skill attribution and license requirements intact when selectively adapting any item.

## Operational status

- The upstream repository is available locally through the submodule when initialized.
- The 3,500 source SKILL.md files are preserved in their upstream folders.
- The 40 canonical Atlas skills plus one compatibility alias remain the active collection under Muse/skills/.
- The upstream catalog is a reference library, not a blanket activation of every skill.
- No upstream script, installer, workflow, or executable was run as part of this import.
- Structural inventory was checked; every skill has not been individually reviewed or behaviorally validated by Atlas.

## Clone instructions

    git clone --recurse-submodules https://github.com/Joao0298/atlas-skills.git

For an existing clone:

    git submodule update --init --recursive
