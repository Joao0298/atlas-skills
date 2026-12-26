# Atlas Skills M2 â€” Static audit report

- Audited scope: **629** skills (OrquestraÃ§Ã£o + SeguranÃ§a).
- Method: static scan of SKILL.md text, frontmatter hints, and SHA-256 integrity fingerprints.
- No skill code was executed. No skill was activated or promoted.
- This is triage, not a human security review or proof of safety.

## Scope by category

- Orquestração: 489
- Segurança: 140

## Risk triage

- CRITICAL: 26
- HIGH: 160
- MEDIUM: 407
- LOW: 36

## Detected indicators (overlapping)

- external_tools: 552
- network_access: 287
- shell_execution: 192
- credential_access: 154
- filesystem_access: 43
- privilege_escalation: 30
- code_loading: 23
- data_exfiltration: 19
- critical_destructive: 7

## Interpretation
- A detected term is an investigation signal, not proof of malicious behavior.
- No detected term does not establish that a skill is safe.
- Review CRITICAL/HIGH findings first; inspect context, provenance, dependencies, network destinations, secrets handling, and side effects.
- LOW means no listed indicator matched, not approved.

## Files
- m2-audit.csv â€” reviewable inventory.
- m2-audit.json â€” full machine-readable results.