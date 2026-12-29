---
name: database-lookup
description: Query scientific and public databases via documented APIs with provenance, rate-limit and secret-handling safeguards. Adapted for Atlas from K-Dense scientific-agent-skills (MIT, pinned v2.72.0).
category: research
---

# Database Lookup

Source: https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/database-lookup
Attribution: Adapted from K-Dense-AI/scientific-agent-skills, Copyright (c) 2025 K-Dense Inc., MIT licence (see docs/imports/k-dense-scientific-agent-skills.md). Upstream scripts were not copied or executed.

## When to use
- Looking up records in documented public/scientific APIs and databases.
- Building a reproducible, sourced dataset from API responses.

## Workflow
1. Identify the authoritative database, its terms, licence and rate limits first.
2. Use documented endpoints only; record query, parameters, date/time and version.
3. Keep raw responses unchanged; transform in a separate, logged step.
4. Handle pagination, retries with backoff and partial failures explicitly.
5. Validate identifiers and units; deduplicate with a stated key.
6. Cite the database and record IDs in every output.

## Human gates
- API keys come from environment/secret storage only; never print, commit or share them.
- Paid or licence-restricted databases (for example DrugBank, COSMIC, OMIM) need human approval and a valid licence.
- No scraping where terms forbid it; no bulk download without permission.

## Evidence
- Query log, source links/IDs, retrieval dates, row counts and validation checks.
