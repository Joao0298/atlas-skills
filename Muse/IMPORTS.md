# Curated imports

This directory records third-party skills added to Atlas after review. Imported skills remain distinct from Atlas-authored skills; each imported `SKILL.md` carries its own source and license note.

## Batch 2026-12-26

Source repository: [aicodedecode/awesome-muse-skills](https://github.com/aicodedecode/awesome-muse-skills)  
Pinned upstream commit: `89322ddad41ddfe4ddcf2df9f62d092cd41b3fce`  
Upstream README states that original skills under `skills/` are MIT-licensed. Confirm the upstream license before redistributing or adapting.

| Skill | Atlas path | Purpose |
|---|---|---|
| `aeo-geo` | [SKILL.md](skills/aeo-geo/SKILL.md) | Answer Engine / Generative Engine Optimization with evidence and measurement |
| `accessibility-design-checker` | [SKILL.md](skills/accessibility-design-checker/SKILL.md) | WCAG-oriented design accessibility review |
| `ai-sdk-ui` | [SKILL.md](skills/ai-sdk-ui/SKILL.md) | Streaming AI chat interfaces and tool-activity UI |
| `business-analyst` | [SKILL.md](skills/business-analyst/SKILL.md) | Requirements, process maps, and gap analysis |
| `customer-success` | [SKILL.md](skills/customer-success/SKILL.md) | Onboarding, customer health, retention, and expansion |
| `docker-pro` | [SKILL.md](skills/docker-pro/SKILL.md) | Dockerfiles, Compose, networking, volumes, and image hygiene |
| `data-scientist` | [SKILL.md](skills/data-scientist/SKILL.md) | End-to-end data science with validation and uncertainty |

## Curation notes

- Seven skills were selected from the upstream catalog's original-skill directory, not bulk-imported.
- Existing Atlas skills were checked by name and the selected additions avoid direct name collisions.
- Similar scopes were considered; this batch adds distinct capabilities rather than duplicating Atlas's n8n, RAG, agent-evaluation, or content-conversion skills.
- Imported text is instructional Markdown. No upstream scripts, installers, binaries, or workflows were copied or executed.
- Structural review was performed; no behavioral execution or independent validation of every technical claim is implied.


## Complete upstream catalog reference — 2026-12-26

The full [aicodedecode/awesome-muse-skills](https://github.com/aicodedecode/awesome-muse-skills) repository is linked as a pinned Git submodule at [Muse/catalog/awesome-muse-skills](catalog/awesome-muse-skills/), commit 89322ddad41ddfe4ddcf2df9f62d092cd41b3fce. The checked-out tree contains 907 original and 2,593 imported SKILL.md files (3,500 total). The upstream imported manifest lists 2,560 entries; 33 additional nested variants exist in the tree. See [catalog/UPSTREAM-SNAPSHOT.md](catalog/UPSTREAM-SNAPSHOT.md) for the inventory and licensing caveats.

This is a reference catalog, not an activation of every upstream skill. The active Atlas set remains 40 canonical skills plus one compatibility alias under Muse/skills/. The submodule preserves upstream paths and licensing; no upstream executable or workflow was run.
