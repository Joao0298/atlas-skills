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


## Addendum — complete upstream catalog linked (2026-12-26)

The earlier audit covered the then-current Atlas-authored/curated skill set only. The upstream aicodedecode/awesome-muse-skills repository has since been inspected and added as a pinned Git submodule at commit 89322ddad41ddfe4ddcf2df9f62d092cd41b3fce. Its tree contains 3,500 SKILL.md files (907 original and 2,593 imported), while the upstream manifests list 907 and 2,560 respectively. The 33 extra imported files are nested variants; 96 names occur in both manifests.

The imported manifest leaves 1,562 license values unspecified; some other entries refer to separate license files or identify proprietary terms. The upstream collection is therefore linked, not bulk relicensed or copied into Atlas-authored content. The 40 canonical Atlas skills plus one compatibility alias remain the active set. No upstream scripts or workflows were executed, and individual behavioral validation of the 3,500 skills remains out of scope. See Muse/catalog/UPSTREAM-SNAPSHOT.md.


## Addendum — M2.2 full catalog code review (2026-12-26)

The M2.2 audit now covers all 3,500 skill records in the pinned upstream catalog. It statically scanned 1,019 recognized code/config files across 272 skill folders; 3,228 skill folders contained no recognized code/config files. No skill folders were missing and no files were skipped.

Two Python syntax defects were confirmed. Minimal patches are stored in patches/upstream/m2.2-syntax-fixes.patch and pass git apply --check. They are not applied to the third-party submodule, which remains pinned at 89322ddad41ddfe4ddcf2df9f62d092cd41b3fce.

After contextual review, 18 indicators remain: two HIGH and sixteen MEDIUM; no CRITICAL findings remain. The HIGH findings concern dynamic execution of caller-supplied Python source and shell=True for CLI-supplied server commands. The MEDIUM set includes filesystem cleanup calls and a fixed-command diagnostic helper. Findings are not proof of exploitability.

Six unit tests for the Atlas static analyzer pass. No imported code, installer, dependency, or skill was executed. Runtime behavior, integration correctness, license compatibility, and exploitability remain outside this static milestone. See Muse/catalog/classification/m2.2/ for reports and evidence.


The earlier M2.1 review also retains two additional HIGH operational concerns in skill-comply: Bash access without demonstrated OS-level sandboxing, and npm/pip setup commands accepting scenario-controlled arguments. These are separate from the 18 M2.2 line-level indicators and remain open. See Muse/catalog/classification/m2.1/m2.1-manual-review.md.


## M2.3 — controlled catalog remediation (2026-12-26)

- A full 3,500-skill working copy is stored at Muse/catalog/atlas-skills-remediated/; the pinned upstream submodule remains unchanged.
- Four M2.1/M2.2 HIGH risk patterns were mitigated in the controlled copy: model-generated in-process Python execution, shell=True server launch, Bash permission without OS isolation, and scenario-controlled npm/pip setup commands.
- Two Python syntax errors were fixed in the controlled copy. An additional pre-existing undefined reward-function reference was repaired with static-only implementations.
- The typescript-expert diagnostic script was also rewritten to use shell=False and no package auto-install.
- 727 Python files compile-checked with zero syntax errors; catalog-wide AST checks for exec/eval, os.system/os.popen, and subprocess shell=True returned zero.
- Atlas tests: 13 passed; skill-comply tests: 21 passed.
- No skill workload was run and no API key was used. A reviewed local image was built and offline-verified in M2.3.1; live model-backed scenarios remain gated on external egress controls and explicit approval.
- Residual: Docker bridge network egress, host Docker daemon/runtime trust, full license review, and non-Python/runtime validation remain open. The local image passed offline fixture checks; no live model call was made.

See docs/m2.3-remediation.md, docs/m2.3.1-docker-sandbox.md, and Muse/catalog/classification/m2.3/.
- A high-confidence secret/artifact screen inspected 9,265 text files in the controlled copy and found zero sensitive-filename, private-key, or common-token indicators. This check is not exhaustive.
