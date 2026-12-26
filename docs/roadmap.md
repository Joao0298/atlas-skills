# Roadmap — NexIA Atlas OS

## Phase 0 — Foundation (now)
- 34 English skills, Portuguese guide, MIT license, skills.json.
- Architecture, company design, roadmap, and safety gates in GitHub.
- Public site and free PDF playbook.

## Phase 1 — Proof (30 days)
- Golden cases for the Top 12 skills.
- Skill validator for frontmatter, links, categories, and unsafe instructions.
- Three public workflows: n8n + WhatsApp, agent evaluation, content-to-conversation.
- Measure delivery without rework, qualified conversations, and first revenue.

## Phase 2 — Product (60 days)
- Searchable skill explorer with copy-ready prompts.
- Diagnostic form and pilot proposal template.
- Case studies only from verified work.
- Weekly trend radar and monthly metrics report.

## Phase 3 — Platform (90 days)
- Versioned skill packs by squad.
- Example repositories for Next.js + Supabase and n8n + WhatsApp.
- Security/evals scorecard for client agents.
- Formation or community only if demand is validated.

## Phase 4 — Scale (H2 2027)
- Multi-agent operations dashboard.
- Client memory/RAG templates with domain separation.
- Partner/affiliate program with quality gates.
- Annual verified-agent report and 2028 thesis.

## Kill criteria
Kill or archive a workflow when it produces no qualified conversation, sale, time saved, or repeatable quality after a fair test. Scale only what passes evidence and economics.


## Catalog governance and static review — 2026-12-26

- [x] Pin and document the upstream Muse catalog revision.
- [x] Classify all 3,500 skill records into the eight Atlas focus areas.
- [x] Complete initial orchestration/security triage (M2).
- [x] Inspect recognized code/config files across the full 3,500-skill catalog (M2.2).
- [x] Publish per-skill coverage, findings, syntax inventory, and contextual review.
- [x] Add a reproducible static-audit script and unit tests.
- [x] Prepare and validate non-invasive patches for two upstream Python syntax defects.
- [ ] Apply upstream fixes through an authorized fork or upstream contribution.
- [ ] Remediate the two HIGH-risk execution patterns before using those helpers with untrusted input.
- [ ] Perform runtime and integration validation only for individually selected skills in disposable isolation.

The static catalog-audit milestone is complete. The broader Atlas product roadmap remains open; the imported catalog is not a tested or production-approved runtime.


## M2.3 — Controlled catalog remediation (2026-12-26)
- [x] Preserve upstream submodule and create a separate 3,500-skill controlled copy.
- [x] Remove in-process execution of model-generated Python; default code reward fails closed.
- [x] Replace shell=True server launcher with JSON argv and shell=False.
- [x] Remove Bash and package-manager setup from skill-comply; require digest-pinned Docker runner.
- [x] Fix two Python syntax defects and one reward preset initialization defect in the controlled copy.
- [x] Remove shell=True and npx auto-install behavior from typescript-expert diagnostics.
- [x] Verify 727 Python files, 13 Atlas unit tests, and 21 skill-comply tests.
- [ ] Build/review a digest-pinned skill-comply image and perform an isolated end-to-end run with network egress controls.
- [ ] Complete per-skill license compatibility and non-Python/runtime review before enabling or redistributing individual skills.

M2.3 code remediation is complete in the controlled copy. The sandbox image and runtime certification remain intentionally pending; the original upstream remains unchanged.
