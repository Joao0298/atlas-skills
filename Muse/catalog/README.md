# Community catalog mirror

Atlas keeps its active, reviewed collection separate from the complete upstream community catalog.

## Structure

- ../skills/ — Atlas active skills (40 canonical skills plus one compatibility alias).
- awesome-muse-skills/ — pinned Git submodule containing the complete upstream repository.
  - skills/ — 907 original skills.
  - skills-imported/ — 2,593 SKILL.md files in the checked-out tree.
  - skills.json and skills-imported.json — upstream catalog manifests.
  - Upstream scripts, website, assets, contribution guide, and license files remain in their original layout.
- UPSTREAM-SNAPSHOT.md — snapshot counts, provenance, license caveats, and clone instructions.

## Use

To clone Atlas with the full catalog:

    git clone --recurse-submodules https://github.com/Joao0298/atlas-skills.git

If Atlas is already cloned:

    git submodule update --init --recursive

The submodule is pinned to a specific upstream commit. The catalog is not automatically activated as 3,500 runtime skills. Select and review individual skills before moving them into the active Atlas collection.

## Licensing

The upstream root MIT license applies only where it has the right to do so. Imported skills retain their own terms. Check the individual skill, its manifest entry, and any referenced LICENSE or NOTICE file before adapting or redistributing it. See the snapshot note for metadata gaps.
