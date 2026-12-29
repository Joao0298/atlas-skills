# Import register: K-Dense scientific-agent-skills

Audited: 2026-12-29. Upstream: https://github.com/K-Dense-AI/scientific-agent-skills (pinned reference v2.72.0 as stated in upstream README at audit time; verify commit hash before any bulk sync).

## Licence
- Repository licence: MIT, Copyright (c) 2025 K-Dense Inc. (LICENSE.md). MIT permits use, copy, modification, distribution, sublicensing and sale, provided the copyright and permission notices are included in all copies or substantial portions. No warranty.
- Important: each upstream skill carries its own `license:` field in SKILL.md frontmatter, and they are not all MIT. Examples checked: scikit-learn = BSD-3-Clause, statsmodels = BSD-3-Clause, citation-management = no licence field found. Only skills individually verified as MIT were imported.
- Upstream removed vendored Anthropic docx/pdf/pptx/xlsx skills in v2.69.0 over licensing; do not re-add them from old tags.

## Structure and compatibility
- Upstream: 177 skills at `skills/<name>/SKILL.md` with optional `scripts/` and `references/`, open Agent Skills standard (Cursor, Claude Code, Codex, Pi, Antigravity). Frontmatter: name, description, allowed-tools, license, metadata.
- Atlas: `claude/skills/<name>/SKILL.md`, frontmatter name/description/category, sections When to use / Workflow / Human gates / Evidence, validated by `scripts/validate_skills.py` (checks name:, description: and link format). Adaptations below follow the Atlas format; upstream `allowed-tools: Read, Bash` was not carried over as a blanket permission.

## Security audit
- Upstream `docs/security-report.md` (Cisco skill-scanner): 177 skills scanned, 631 findings (Critical 32, High 21, Medium 101, Low 68, Info 409). Verdicts: SAFE 159/177 (89.8%), CAUTION 11, DO_NOT_INSTALL 7.
- Risks in general: Python scripts, network/API calls, API keys via environment/.env, paid or licence-restricted databases (for example DrugBank, COSMIC, OMIM). No upstream scripts were copied or executed for this import.

## Imported (SAFE verdict + individual MIT licence verified, priority domains)
- statistical-analysis (statistics) - upstream skills/statistical-analysis, licence MIT, scanner INFO/SAFE.
- shap-model-explainability (ML) - upstream skills/shap, licence MIT, scanner INFO/SAFE.
- scientific-writing (technical writing) - upstream skills/scientific-writing, licence MIT, scanner INFO/SAFE.
- peer-review (research) - upstream skills/peer-review, licence MIT, scanner INFO/SAFE.
- market-research-reports (finance) - upstream skills/market-research-reports, licence MIT, scanner INFO/SAFE.
- database-lookup (research/data) - upstream skills/database-lookup, licence MIT, scanner INFO/SAFE.

Each imported file is an Atlas adaptation with attribution and a link to the upstream skill, human gates and evidence requirements. Validate with: python3 scripts/validate_skills.py

## Quarantine (do not import without individual review)
- Non-SAFE (18): CRITICAL autoskill, citation-management, infographics, latex-posters, literature-review, open-notebook, research-lookup, scientific-schematics, scientific-slides; HIGH esm, geomaster, hugging-science, modal, pytorch-lightning, torch-geometric, torchdrug, transformers, waypoint-bio. Note literature-review and citation-management are in this group despite being otherwise attractive.
- Non-MIT or unverified licence: for example scikit-learn (BSD-3-Clause), statsmodels (BSD-3-Clause), citation-management (no licence field). BSD skills may be usable with their own notice, but were excluded under the MIT-only rule for this import.
- Paid/licence-restricted database skills until a valid licence is confirmed.
- Any skill with scripts that need network/secrets until scripts are read line by line; never execute upstream scripts unreviewed.

## NOTICE / attribution
Adapted skills in this repository derived from K-Dense-AI/scientific-agent-skills are Copyright (c) 2025 K-Dense Inc. and used under the MIT licence:

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions: The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software. THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

## Next steps
- Run scripts/validate_skills.py locally/CI and fix any pre-existing failures separately from this import.
- Before importing more of the 159 SAFE skills, verify each individual licence field and pin the exact upstream commit; consider a scripted sync that only copies SKILL.md text, never executes scripts, and diffs for review.
- Security-domain skills were not prominent upstream; keep Atlas native security skills as the source for that domain.
