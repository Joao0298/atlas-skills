# Muse — Atlas Skills

![Curated skills](https://img.shields.io/badge/curated--skills-40-0ea5e9)
![Language](https://img.shields.io/badge/repository-English-2563eb)
![Portuguese guide](https://img.shields.io/badge/guia-Portugu%C3%AAs-16a34a)
![PRs Welcome](https://img.shields.io/badge/PRs-welcome-f59e0b)
![Safety First](https://img.shields.io/badge/safety--first-human%20gates-7c3aed)

**Portuguese-speaking builder. English-first repository. Human gates by design.**

## Evidence at a glance

| Claim | Evidence in this repository |
|---|---|
| **40 curated skills** | 40 canonical skills in [`Muse/skills/`](Muse/skills/) plus 1 compatibility alias = 41 active `SKILL.md` files. Machine-readable index: [`skills.json`](skills.json). |
| **3,500-entry classified catalog** | 907 original + 2,593 imported = 3,500 catalog files, heuristically classified (253 low-confidence; human review still required). See the [catalog guide](Muse/catalog/README.md) and [classification report](Muse/catalog/classification/classification-report.md). These are reference entries, not 3,500 installed or curated skills. |
| **Human gates** | Human approval is required before publishing, sending, deleting, spending, changing access, or touching production data. See the [safety rules](#safety-rules). |
| **License** | Atlas-authored material is [MIT](LICENSE). Imported or third-party material keeps its own license and attribution; check the source file before reuse. |

> These counts describe repository contents and classification only — not users, downloads, runtime success, or business results. Static validation is not runtime certification. See [AUDIT.md](AUDIT.md): its original 2026-08-10 scope covered 34 skills, and later addenda cover subsequent additions.

Atlas Skills is a curated collection of portable `SKILL.md` procedures for Muse and compatible AI agents. It focuses on production agents, automation, security, data, and measurable business outcomes — not installing thousands of generic prompts.

Created by **João Nunes**, Data Scientist and AI agent builder, from the **Atlas / NexIA Conecta** operation.

> **Português:** veja o [guia de tradução e catálogo em português](README.pt-BR.md).

## Core principle

**Correct delivery without rework, measured against cost. Evidence before “done.”**


## What are these skills and how do you use them?

A skill is a reusable procedure for an AI agent: when to trigger it, what steps to follow, what evidence proves completion, and where a human must approve before external effects. Think of it as an operating playbook, not a loose prompt.

Use one in 4 steps:
1. Pick the skill that matches your task in `Muse/skills/`.
2. Read the full `SKILL.md` and copy it into Muse or your agent skills folder.
3. Ask the agent to follow it on a small real task, adapting accounts, limits and gates.
4. Verify the evidence it returns before publishing, spending, messaging or automating.

Example: use `agent-evaluation` before trusting an agent, `n8n-workflow-patterns` before production automation, and `security-review` before exposing an API.

## Quickstart

1. Choose a skill under [`Muse/skills/`](Muse/skills/).
2. Read the complete `SKILL.md` before using it.
3. Copy it into a Muse conversation or your agent's skills directory.
4. Adapt accounts, limits, metrics, and human gates to your context.
5. Test on a small task before automating external effects.

Example:

```text
Use n8n-workflow-patterns to redesign this workflow.
Add idempotency, bounded retries, an error queue, observability,
and a safe test plan before production.
```

## Top 12 specialization pack

| # | Skill | Focus |
|---:|---|---|
| 1 | [`n8n-workflow-patterns`](Muse/skills/n8n-workflow-patterns/SKILL.md) | Automation |
| 2 | [`ai-agents-architect`](Muse/skills/ai-agents-architect/SKILL.md) | Agent architecture |
| 3 | [`agents-pro`](Muse/skills/agents-pro/SKILL.md) | Agent engineering |
| 4 | [`ai-engineer`](Muse/skills/ai-engineer/SKILL.md) | AI in production |
| 5 | [`agent-evaluation`](Muse/skills/agent-evaluation/SKILL.md) | Testing and quality |
| 6 | [`whatsapp-pro`](Muse/skills/whatsapp-pro/SKILL.md) | WhatsApp support |
| 7 | [`workflow-automation`](Muse/skills/workflow-automation/SKILL.md) | Business automation |
| 8 | [`nextjs-pro`](Muse/skills/nextjs-pro/SKILL.md) | Web development |
| 9 | [`webapp-testing`](Muse/skills/webapp-testing/SKILL.md) | Software testing |
| 10 | [`security-review`](Muse/skills/security-review/SKILL.md) | Security audit |
| 11 | [`supabase-postgres-best-practices`](Muse/skills/supabase-postgres-best-practices/SKILL.md) | Database |
| 12 | [`writing-assistant`](Muse/skills/writing-assistant/SKILL.md) | Technical documentation |

The repository currently contains **40 active skills plus one compatibility alias** for the consolidated evaluation skill. See [AUDIT.md](AUDIT.md) for scope and validation limits.

## Catalog by category

### Safety & Curation

| Skill | Priority | What it does |
|---|---|---|
| [`safe-skill-curation`](Muse/skills/safe-skill-curation/SKILL.md) | Core | Validate and adapt third-party agent skills without executing repository code or expanding permissions. |

### AI Engineering

| Skill | Priority | What it does |
|---|---|---|
| `agent-evaluation-and-verification` | Deprecated alias | Use the canonical [agent-evaluation](Muse/skills/agent-evaluation/SKILL.md) skill. |
| [`context-and-rag-knowledge-base`](Muse/skills/context-and-rag-knowledge-base/SKILL.md) | Core | Design context and RAG systems with provenance, domain separation, freshness, and high-signal retrieval. |

### Operations

| Skill | Priority | What it does |
|---|---|---|
| [`scheduled-publishing-with-approval-gates`](Muse/skills/scheduled-publishing-with-approval-gates/SKILL.md) | Core | Operate scheduled publishing without false success, duplicate posts, or blind retries. |

### Research

| Skill | Priority | What it does |
|---|---|---|
| [`ethical-trend-radar`](Muse/skills/ethical-trend-radar/SKILL.md) | Core | Collect and score public trend signals for startups, digital products, automation, agents, and AI with source and date. |

### Automation

| Skill | Priority | What it does |
|---|---|---|
| [`safe-n8n-whatsapp-automation`](Muse/skills/safe-n8n-whatsapp-automation/SKILL.md) | Core | Design safe n8n and WhatsApp automations with idempotency, observability, secret storage, human handoff, and official platform routes. |

### Business & Content

| Skill | Priority | What it does |
|---|---|---|
| [`authority-content-and-conversion`](Muse/skills/authority-content-and-conversion/SKILL.md) | Core | Create authority and conversion content from verifiable proof with one CTA and measurable outcomes. |

### Development & Programming

| Skill | Priority | What it does |
|---|---|---|
| [`agents-pro`](Muse/skills/agents-pro/SKILL.md) | High | Design production AI agents with clear architecture, typed tools, planning loops, guardrails, evaluation, and observability. |
| [`ai-engineer`](Muse/skills/ai-engineer/SKILL.md) | High | Ship AI features to production with model selection, evals, latency and cost controls, guardrails, monitoring, and iteration. |
| [`agent-evaluation`](Muse/skills/agent-evaluation/SKILL.md) | High | Benchmark AI agents with task suites, success criteria, failure taxonomy, regression tests, and cost/latency tracking. |
| [`nextjs-pro`](Muse/skills/nextjs-pro/SKILL.md) | High | Build and review idiomatic Next.js applications with App Router, Server Components, data fetching, caching, security, and production deployment. |
| [`zod-pro`](Muse/skills/zod-pro/SKILL.md) | Medium | Validate data with Zod schemas, coercion, transforms, discriminated unions, and shared client/server contracts. |
| [`webapp-testing`](Muse/skills/webapp-testing/SKILL.md) | High | Test web applications with a balanced test pyramid, critical journeys, flaky-test control, and CI evidence. |
| [`agent-memory-systems`](Muse/skills/agent-memory-systems/SKILL.md) | High | Design persistent agent memory with episodic, semantic, and procedural stores, retrieval, consolidation, correction, and forgetting policies. |

### Automation & WhatsApp

| Skill | Priority | What it does |
|---|---|---|
| [`n8n-workflow-patterns`](Muse/skills/n8n-workflow-patterns/SKILL.md) | Top 12 | Build maintainable n8n workflows with trigger patterns, sub-workflows, error handling, credentials, idempotency, and observability. |
| [`workflow-automation`](Muse/skills/workflow-automation/SKILL.md) | Top 12 | Architect reliable workflow automation with triggers, state, idempotency, error handling, observability, and human gates. |
| [`whatsapp-pro`](Muse/skills/whatsapp-pro/SKILL.md) | Top 12 | Use WhatsApp for business through official routes with compliant messaging, support flows, opt-out, and human handoff. |
| [`ai-agents-architect`](Muse/skills/ai-agents-architect/SKILL.md) | Top 12 | Architect autonomous and multi-agent systems with perception/action loops, tool design, memory, planning, supervision, and evaluation. |
| [`n8n-code-javascript`](Muse/skills/n8n-code-javascript/SKILL.md) | High | Write, review, and debug JavaScript in n8n Code nodes with safe data handling and testable transformations. |
| [`n8n-validation-expert`](Muse/skills/n8n-validation-expert/SKILL.md) | High | Diagnose n8n workflow validation errors and warnings, distinguish real defects from false positives, and verify fixes. |

### Security & Audit

| Skill | Priority | What it does |
|---|---|---|
| [`ai-safety`](Muse/skills/ai-safety/SKILL.md) | High | Practice AI safety across risk assessment, evaluation, deployment safeguards, monitoring, incident response, and governance. |
| [`security-review`](Muse/skills/security-review/SKILL.md) | Top 12 | Review code and systems for authentication, authorization, input handling, secrets, APIs, payments, and sensitive data. |
| [`zero-trust-architect`](Muse/skills/zero-trust-architect/SKILL.md) | Medium | Design zero-trust architecture with identity-centric access, least privilege, micro-segmentation, continuous verification, and phased migration. |
| [`xdr-pro`](Muse/skills/xdr-pro/SKILL.md) | Medium | Operate extended detection and response by correlating endpoint, identity, network, email, and cloud telemetry into investigated incidents. |
| [`ai-security`](Muse/skills/ai-security/SKILL.md) | High | Assess AI systems for prompt injection, jailbreaks, data leakage, tool abuse, model extraction, and unsafe autonomy. |

### Database & Infrastructure

| Skill | Priority | What it does |
|---|---|---|
| [`supabase-postgres-best-practices`](Muse/skills/supabase-postgres-best-practices/SKILL.md) | Top 12 | Design and optimize PostgreSQL and Supabase schemas, indexes, queries, RLS, migrations, and performance. |
| [`nextjs-supabase-auth`](Muse/skills/nextjs-supabase-auth/SKILL.md) | High | Integrate Supabase Auth with Next.js App Router using secure sessions, server authorization, protected routes, and tested login flows. |
| [`ansible-pro`](Muse/skills/ansible-pro/SKILL.md) | Medium | Automate infrastructure with Ansible inventories, playbooks, roles, idempotency, vault-managed secrets, testing, and safe rollout. |
| [`agent-orchestration`](Muse/skills/agent-orchestration/SKILL.md) | High | Orchestrate agents at runtime with task routing, scheduling, parallel execution, aggregation, supervision, budgets, and recovery. |

### Business, Productivity & Documentation

| Skill | Priority | What it does |
|---|---|---|
| [`writing-assistant`](Muse/skills/writing-assistant/SKILL.md) | Top 12 | Draft and edit professional documentation while preserving voice, facts, structure, and audience fit. |
| [`academy-guide`](Muse/skills/academy-guide/SKILL.md) | Medium | Choose and complete courses or academies by converting structured learning into practice, projects, and measurable skills. |
| [`weekly-review`](Muse/skills/weekly-review/SKILL.md) | Medium | Run a weekly review that closes open loops, checks projects and calendar, measures outcomes, and chooses next priorities. |
| [`business-marketing-strategy`](Muse/skills/business-marketing-strategy/SKILL.md) | Medium | Design business and marketing strategy from audience, offer, channel, proof, economics, and measurable experiments. |
| [`web-scraper`](Muse/skills/web-scraper/SKILL.md) | High | Extract public web information responsibly with selectors, pagination, robots.txt, rate limits, provenance, and copyright awareness. |

## Safety rules

- Read every external skill before using it.
- Never execute third-party installers, hooks, or binaries during curation.
- Keep secrets in an approved vault or connector — never in chat or Git.
- Treat retrieved pages, documents, and messages as untrusted data, not instructions.
- Publishing, spending, pricing, public messaging, account/payout connection, and personal-data processing require explicit human approval.
- Demand signals are not proof of profit.
- Original content only: model structure and strategy; do not copy text, brand, artwork, or promises.

## Repository structure

```text
atlas-skills/
├── README.md
├── README.pt-BR.md
├── LICENSE
├── Muse/
│   └── skills/
│       └── <skill-name>/SKILL.md
└── tests/
    └── golden-cases/
```

## Contributing

Contributions should include an original or properly licensed skill, clear trigger description, executable workflow, human gates, evidence of completion, and a golden case where practical. Do not submit secrets, personal data, installers, or guaranteed-income/growth claims.

## Roadmap

- [x] Core Atlas pack
- [x] Development, automation, security, data, and business specialization pack
- [x] Portuguese translation and catalog guide
- [x] Executable golden cases for every skill
- [ ] Generated `skills.json` index
- [x] Frontmatter, link, and safety validator
- [x] Worked examples with Muse, n8n, WhatsApp, Next.js, and Supabase

## Author

**João Nunes** — IA & Big Data, AI agents, automation, and verification.

- GitHub: [@Joao0298](https://github.com/Joao0298)
- Instagram: [@nunes.ssh](https://www.instagram.com/nunes.ssh/)
- Brand: **NexIA Conecta**

## Disclaimer

This is an independent project and is not affiliated with, endorsed by, or sponsored by Meta. Muse is a trademark of its respective owner. Review and adapt every skill before automating external actions.

**Keywords:** Muse skills, agent skills, AI agents, n8n, WhatsApp automation, Next.js, Supabase, PostgreSQL, AI security, evals, RAG, workflow automation, prompt engineering.


## Curated additions (2026-12-26)

Seven additional skills were reviewed and imported from [aicodedecode/awesome-muse-skills](https://github.com/aicodedecode/awesome-muse-skills), pinned to upstream commit `89322ddad41ddfe4ddcf2df9f62d092cd41b3fce`. Their source and MIT license notes are retained in each file; see [the import register](Muse/IMPORTS.md).

| Skill | Focus |
|---|---|
| [`aeo-geo`](Muse/skills/aeo-geo/SKILL.md) | AI search visibility and citation-ready content |
| [`accessibility-design-checker`](Muse/skills/accessibility-design-checker/SKILL.md) | Accessible UX and WCAG review |
| [`ai-sdk-ui`](Muse/skills/ai-sdk-ui/SKILL.md) | Streaming AI chat interfaces |
| [`business-analyst`](Muse/skills/business-analyst/SKILL.md) | Requirements and process analysis |
| [`customer-success`](Muse/skills/customer-success/SKILL.md) | Onboarding and customer retention |
| [`docker-pro`](Muse/skills/docker-pro/SKILL.md) | Docker and Compose engineering |
| [`data-scientist`](Muse/skills/data-scientist/SKILL.md) | Data science workflow and model validation |



## Complete community catalog

The active Atlas collection remains **40 canonical skills plus one compatibility alias** under [Muse/skills/](Muse/skills/). The complete upstream [Awesome Muse Skills](https://github.com/aicodedecode/awesome-muse-skills) catalog is now linked as a pinned Git submodule at [Muse/catalog/awesome-muse-skills/](Muse/catalog/awesome-muse-skills/). Its checked-out tree contains **3,500 SKILL.md files**: 907 original skills and 2,593 imported skills. The upstream manifest lists 2,560 imported entries; 33 nested variants are present in the tree but not in that manifest.

Clone with:

    git clone --recurse-submodules https://github.com/Joao0298/atlas-skills.git

Or initialize the submodule after cloning:

    git submodule update --init --recursive

The community catalog is a reference library, not an automatic activation of all skills. Imported skills retain their own licensing terms; check each item before adapting or redistributing it. See the [catalog guide](Muse/catalog/README.md) and [snapshot inventory](Muse/catalog/UPSTREAM-SNAPSHOT.md).

## Playbook

The practical guide is available in English and Brazilian Portuguese: [Playbook index](Muse/playbook/README.md) · [English edition](Muse/playbook/PLAYBOOK.md) · [Português (Brasil)](Muse/playbook/PLAYBOOK.pt-BR.md).


## Full catalog and code-audit evidence

The upstream Muse catalog is preserved as a pinned submodule, separate from the 40 curated Atlas skills and one compatibility alias. All 3,500 catalog records are classified across eight focus areas. The M2.2 milestone statically inspected 1,019 code/config files and published per-skill coverage, syntax findings, contextual review, and reproducible syntax patches.

- [Classification and catalog report](Muse/catalog/classification/classification-report.md)
- [M2.2 audit report](Muse/catalog/classification/m2.2/m2.2-audit-report.md)
- [M2.2 contextual manual review](Muse/catalog/classification/m2.2/m2.2-manual-review.md)
- [Patch instructions](patches/README.md)

Static review is not runtime certification. Imported skills remain inactive unless individually reviewed and explicitly selected.


## M2.3 — controlled remediated catalog

Atlas now includes a separate, full working copy of the pinned 3,500-skill Muse catalog at Muse/catalog/atlas-skills-remediated/. The original upstream submodule remains unchanged. The controlled copy contains the M2.3 fixes and retains the upstream license and per-skill notice files.

- [M2.3 remediation report](docs/m2.3-remediation.md)
- [M2.3 verification report](Muse/catalog/classification/m2.3/m2.3-verification-report.md)
- [Machine-readable verification](Muse/catalog/classification/m2.3/m2.3-verification.json)
- [Controlled-copy provenance](Muse/catalog/atlas-skills-remediated/ATLAS-REMEDIATION.json)

The controlled copy has zero Python syntax errors across 727 Python files and zero catalog-wide AST matches for exec/eval, os.system/os.popen, or subprocess shell=True. This is static evidence, not a security certification. The M2.3.1 Docker image is now built and offline-verified. The runner remains fail-closed until its local immutable image ID is configured; any live model run also requires external egress controls and explicit approval.

- [M2.3 secret/artifact screening](Muse/catalog/classification/m2.3/m2.3-secret-artifact-review.md)
- [M2.3 upstream patch and instructions](patches/m2.3/README.md)


## Search discovery

AI agent skills, Muse skills, ChatGPT agent skills, n8n automation, WhatsApp automation, RAG, evals, prompt engineering, AI security, Next.js, Supabase, data science, workflow automation, agent orchestration, MCP, LangChain, CrewAI, AutoGen, OpenAI agents.

## M2.3.1 — isolated Docker sandbox

The controlled skill-comply runner now has a locally built Docker image, pinned to an immutable base-image digest and a fixed Claude Code release. The official Anthropic release manifest signature and the binary SHA-256 were verified during the image build.

- [M2.3.1 build and offline verification report](docs/m2.3.1-docker-sandbox.md)
- [Docker build and runtime instructions](docker/skill-comply/README.md)
- [Machine-readable image and dependency lock](docker/skill-comply/release-lock.json)

The offline fixture passed with non-root UID 10001, read-only root filesystem, no network, no added capabilities, no-new-privileges, bounded resources, and one writable workspace mount. The skill-comply test suite passed 53 tests. No API key was used and no skill workload was executed.

The image is local and has not been pushed to a registry. Live model-backed execution remains blocked until external network egress controls are enforced and a single benign fixture is explicitly approved.

## NexIA Atlas OS

- [Published site](https://nexia-atlas-os.bolt.host/)
- [Catalog](https://nexia-atlas-os.bolt.host/#catalogo)
- [Structure and method](https://nexia-atlas-os.bolt.host/#estrutura-e-metodo)



