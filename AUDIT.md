# Atlas Skills — Repository Audit

**Audit date:** 2026-12-26  
**Branch reviewed:** `main`  
**Scope:** all repository files and all 34 current `Muse/skills/*/SKILL.md` files.

## Executive result

- 34 `SKILL.md` files found in the recursive Git tree: 33 active skills and one compatibility alias.
- All 34 files were readable UTF-8 Markdown with YAML-style frontmatter.
- No executable code blocks were found in the 34 skill files. The skills are instruction documents, not runnable plugins or scripts.
- The repository tree contains no tracked `.js`, `.ts`, `.py`, `.sh`, or workflow automation source files. This audit therefore does not claim to have executed or tested software code.
- The README's 34-skill badge matches the current file count.
- The ten-category / 134-skill / 21-plugin community snapshot supplied to this project is treated as reference data, not as content copied into Atlas.

## Findings to address

### 1. Evaluation capability — resolved

`agent-evaluation` is now the canonical evaluation skill and includes the distinct procedures from the older evaluation guide. `agent-evaluation-and-verification` is retained only as a compatibility alias pointing to the canonical file; it is not an independent active skill.

### 2. Category metadata

The current skill frontmatter uses several legacy group labels rather than the ten-category reference taxonomy. Two misleading assignments were corrected during this audit:
- `ai-agents-architect` now uses Development & Programming.
- `agent-orchestration` now uses Development & Programming.

Other frontmatter category labels remain legacy groupings; use the category map for the ten-category audience taxonomy.

Use [the category map](Muse/catalog/CATEGORY-MAP.md) as the canonical classification guide. Cross-cutting security and governance tags should remain separate from the ten audience categories.

### 3. Overlapping but distinct automation skills

- `n8n-workflow-patterns`: implementation patterns specific to n8n.
- `workflow-automation`: vendor-neutral process architecture.
- `safe-n8n-whatsapp-automation`: safety and WhatsApp-specific operational constraints.
- `whatsapp-pro`: WhatsApp business channel policy and support flow.

Keep these scopes explicit; do not load all four for every task.

### 4. README and catalogue claims

The README is a hand-maintained catalogue. Its badge count is consistent with the current tree, but the community snapshot numbers and plugin counts have not been independently verified in this audit. Add a dated upstream source URL before presenting those counts as independently verified facts.

### 5. Licence and provenance

The repository includes an MIT license. That license can only be applied to material the repository owner has rights to license. For any skill adapted from another project, record the upstream source, revision, original license, required attribution, and the exact nature of the adaptation. Do not assume a third-party skill is MIT-compatible.

## Structural checks performed

- [x] Recursive Git tree inspected; no truncation.
- [x] All 34 `SKILL.md` files fetched and read.
- [x] Frontmatter includes `name`, `description`, and `category`.
- [x] Skill names correspond to their directory slugs.
- [x] No executable code fences in skill documents.
- [x] No script files are present in the repository tree.
- [x] README and Portuguese guide links correspond to the listed skill paths.
- [x] Golden-case file explicitly says cases are acceptance criteria, not executed tests.

## Not performed

- No plugin, script, installer, or third-party code was executed.
- No automated golden-case runner exists in the repository, and the golden cases were not executed.
- No live social platform, WhatsApp, payment, account, or publishing integration was activated.
- The upstream community catalogue and its 62 guides were not independently fetched because the supplied text did not include its source URL.

## Release status

**Structural review: passed with documentation and taxonomy findings.**  
**Behavioral validation: pending.**  
**Production activation: not authorized by this audit.**
