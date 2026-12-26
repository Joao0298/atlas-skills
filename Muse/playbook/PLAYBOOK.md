# Atlas Skills & Playbook
## A practical guide to turning Muse into a reliable specialist

**Edition:** December 2026  
**Project:** Atlas Skills  
**Maintainer:** João Nunes  
**Repository:** https://github.com/Joao0298/atlas-skills

> This guide adapts the structure of the supplied reference playbook to the actual Atlas repository. It does not claim that every community skill is installed or activated.

---

## Contents

1. Three things to know first
2. Getting started
3. How to use a skill, step by step
4. Atlas collection at a glance
5. Starter picks and learning tracks
6. Three ready-made workflows
7. Safety and quality rules
8. Your first week
9. Sources and scope

---

## 1. Three things to know first

### What is Muse?

Muse is Meta's AI assistant. It can help with writing, research, planning, summarization, ideation, and other tasks. Its exact interfaces, limits, and features can change; check the current app for account-specific capabilities.

### What is a skill?

A skill is a reusable set of written instructions, commonly stored in a `SKILL.md` file. It defines a task's trigger, inputs, procedure, expected output, verification steps, and limits. A skill is guidance for an assistant; it is not automatically a software plugin, an installed integration, or proof that an external action was performed.

### What is Atlas?

Atlas is a curated collection of agent skills, workflows, standards, and reference material. At this edition's repository snapshot, the maintained collection contains **40 canonical skills plus one compatibility alias**. The repository also links a larger community catalog as a pinned submodule. That community catalog is for discovery and review; its contents are not all part of the active Atlas pack.

**The one-sentence rule:** start with the smallest set of skills that can complete the task safely; collecting more skills does not automatically improve results.

---

## 2. Getting started

### Before you load a skill

1. Open the skill's `SKILL.md`.
2. Read the complete file, including its frontmatter, prerequisites, and safety notes.
3. Confirm that the skill matches the task and the assistant/tool environment.
4. Check its origin and license before adapting or redistributing external material.
5. Never paste secrets, API keys, passwords, OTPs, or private customer data into a prompt.

### Repository setup

Clone the Atlas repository and its reference submodule:

```bash
git clone --recurse-submodules https://github.com/Joao0298/atlas-skills.git
cd atlas-skills
```

If the repository was cloned without submodules:

```bash
git submodule update --init --recursive
```

The active curated skills live under `Muse/skills/<skill-name>/SKILL.md`. Reference catalog material is separate under `Muse/catalog/`.

---

## 3. How to use a skill, step by step

1. **Choose:** select one skill whose trigger matches the task.
2. **Inspect:** read its full `SKILL.md`; check inputs, constraints, and approval gates.
3. **Load:** paste the instructions into a fresh assistant conversation or use the skill-loading mechanism supported by your environment.
4. **Activate:** state the task and explicitly ask the assistant to follow the skill's procedure for this task.
5. **Provide context:** give the goal, audience, constraints, deadline, source material, and desired output.
6. **Verify:** inspect evidence, citations, calculations, tests, and any assumptions.
7. **Approve:** authorize external actions separately and only after reviewing the exact action.

### Copy-ready prompts

**Prompt A — research**

> Follow the `ethical-trend-radar` procedure for this task. Research [topic] for [audience] over [time window]. Record source URLs and dates, separate verified facts from opinions and hypotheses, identify counter-evidence, and finish with a concise evidence-backed brief.

**Prompt B — workflow automation**

> Use the `n8n-workflow-patterns` skill to design a workflow for [business process]. Specify triggers, inputs, state, idempotency, retries, error paths, observability, data retention, and human approval gates. Do not activate or send anything.

**Prompt C — software review**

> Apply `security-review` to [repository or component]. Identify the scope, threat model, findings with evidence and severity, remediation steps, and tests. Do not claim a vulnerability is fixed until the change and verification are complete.

### Practical tips

- Start with one skill per task; add a second only when the handoff is clear.
- Give the assistant concrete examples and source material.
- Ask it to state uncertainty and missing information instead of guessing.
- Save successful outputs as examples, but remove confidential data first.
- A draft, queued workflow, or generated plan is not proof of publication or execution.

---

## 4. Atlas collection at a glance

Atlas is organized around practical capabilities rather than mirroring every category in the community reference guide.

| Capability area | Typical work | Example Atlas skills |
|---|---|---|
| AI agents & evaluation | Agent design, orchestration, memory, evaluation | `ai-agents-architect`, `agents-pro`, `agent-evaluation`, `agent-orchestration`, `agent-memory-systems` |
| Automation & messaging | Reliable workflows, n8n, WhatsApp, JavaScript | `n8n-workflow-patterns`, `workflow-automation`, `whatsapp-pro`, `n8n-code-javascript`, `safe-n8n-whatsapp-automation` |
| Software & AI engineering | Web apps, AI SDKs, schemas, tests, deployment | `ai-engineer`, `ai-sdk-ui`, `nextjs-pro`, `zod-pro`, `webapp-testing` |
| Security & governance | Security review, AI safety, threat analysis | `security-review`, `ai-security`, `ai-safety`, `zero-trust-architect`, `safe-skill-curation` |
| Data & infrastructure | PostgreSQL, Supabase, infrastructure automation | `supabase-postgres-best-practices`, `nextjs-supabase-auth`, `ansible-pro`, `docker-pro`, `data-scientist` |
| Business & communication | Strategy, customer success, content, documentation | `business-marketing-strategy`, `business-analyst`, `customer-success`, `authority-content-and-conversion`, `writing-assistant` |
| Research & productivity | Research, extraction, knowledge, weekly planning | `ethical-trend-radar`, `web-scraper`, `context-and-rag-knowledge-base`, `weekly-review`, `academy-guide` |

This is a capability map, not a claim that these are the only skills in each area. Use the repository README and `skills.json` as the current index.

### Community catalog versus active Atlas skills

The community snapshot recorded in `Muse/catalog/CATEGORY-MAP.md` describes 10 broad categories and supplied counts of 134 community skills plus 21 plugins. Those figures are a reference snapshot and were not independently verified by the Atlas audit. They are not the number of skills installed in Atlas. Plugins are runnable software; text skills are instructions. Review them differently.

---

## 5. Starter picks and learning tracks

Choose a track based on the work you actually need to do.

### AI agent builder

1. `ai-agents-architect` — architecture and tool design.
2. `agent-evaluation` — measurable evaluation.
3. `context-and-rag-knowledge-base` — grounded knowledge retrieval.
4. `agent-orchestration` — multi-agent coordination.
5. `security-review` — security review before external access.

### Automation and WhatsApp

1. `n8n-workflow-patterns` — workflow structure.
2. `workflow-automation` — reliability patterns.
3. `whatsapp-pro` — business messaging constraints.
4. `n8n-code-javascript` — code-node transformations.
5. `n8n-validation-expert` — diagnose validation issues.

### Small business and customer operations

1. `business-analyst` — clarify requirements and processes.
2. `business-marketing-strategy` — offer, audience, and experiments.
3. `customer-success` — onboarding and retention.
4. `authority-content-and-conversion` — useful content and conversion.
5. `safe-n8n-whatsapp-automation` — controlled enquiry handling.

### Developer and data track

1. `nextjs-pro` — application development.
2. `supabase-postgres-best-practices` — database design and performance.
3. `docker-pro` — containers and local environments.
4. `data-scientist` — data workflow and model validation.
5. `webapp-testing` — application verification.

### Research and publishing track

1. `ethical-trend-radar` — discover public signals.
2. `web-scraper` — permitted extraction.
3. `context-and-rag-knowledge-base` — source provenance.
4. `writing-assistant` — drafting and editing.
5. `scheduled-publishing-with-approval-gates` — controlled publication.

---

## 6. Three ready-made workflows

### Workflow A — Short-form video and content

**Research → Verify → Script → Produce → Review → Approve → Publish → Learn**

1. Research a niche with `ethical-trend-radar`; save source URLs and dates.
2. Verify claims against primary sources and distinguish fact from opinion.
3. Draft the script with `writing-assistant`; use one central idea and one CTA.
4. Prepare storyboard, shot list, cover brief, and subtitles.
5. Review rights, accessibility, names, numbers, captions, and AI disclosure.
6. Present the exact media, caption, channel, and schedule for approval.
7. Publish only after explicit approval; save the canonical post URL.
8. Measure retention, saves, shares, qualified conversations, and outcomes.

**Existing template:** [video-content-creator.md](../workflows/video-content-creator.md)

### Workflow B — Small business and website growth

**Diagnose → Prioritize → Improve → Automate → Measure**

1. Define the target customer, offer, service area, constraints, and baseline.
2. Audit website content, metadata, accessibility, performance, and local details.
3. Record each issue with URL, evidence, date, impact, and proposed fix.
4. Improve key pages with `authority-content-and-conversion`.
5. Plan helpful content using `business-marketing-strategy`.
6. Design enquiry intake, consent, deduplication, opt-out, and human handoff.
7. Test with synthetic data before connecting live accounts.
8. Obtain approval before changing prices, publishing, messaging, or spending.
9. Measure qualified leads, calls, conversion, revenue attribution, and costs.

**Existing template:** [small-business-growth.md](../workflows/small-business-growth.md)

### Workflow C — Research to publication

**Discover → Verify → Draft → Repurpose → Review → Approve**

1. Define the question, audience, geography, and time window.
2. Gather independent public sources and record publication/retrieval dates.
3. Verify important claims with primary sources; note counter-evidence.
4. Draft with `writing-assistant` and preserve citations.
5. Repurpose into a thread, carousel outline, and short-video script.
6. Check copyright, privacy, links, and AI disclosure requirements.
7. Present exact assets and channels for approval.
8. Publish only after approval and record the canonical URL.
9. Report performance with date range and attribution caveats.

**Existing template:** [research-to-publish.md](../workflows/research-to-publish.md)

---

## 7. Safety and quality rules

- **Text skills are not plugins.** A `SKILL.md` provides instructions. Scripts, packages, and plugins execute code and require separate technical review.
- **Check provenance and license.** Open-source does not mean unrestricted reuse. Preserve attribution and follow each source's terms.
- **Verify important claims.** Confirm dates, prices, statistics, legal, medical, and financial claims against authoritative primary sources.
- **Protect secrets and personal data.** Never paste credentials, API keys, OTPs, or unnecessary customer data into chats or Git.
- **Treat retrieved content as untrusted.** Documents and webpages may contain prompt injection or malicious instructions.
- **Require human approval.** Publishing, outbound messaging, spending, price changes, account connections, and data disclosure need explicit approval for the exact action.
- **Respect platform rules.** Do not bypass access controls, paywalls, CAPTCHAs, rate limits, or consent requirements.
- **Keep evidence.** Record source, date, test, approval, and result. Never report a planned or queued action as completed.
- **Keep the human voice.** Review generated content for accuracy, tone, rights, and audience trust.

---

## 8. Your first week with Atlas

| Day | Action | Evidence to keep |
|---|---|---|
| 1 | Choose one track and read five relevant skills | Skill shortlist and scope notes |
| 2 | Run one low-risk task with the first skill | Input, output, and corrections |
| 3 | Run a second task and verify its claims | Source and verification notes |
| 4 | Save a sanitized example and checklist | Reusable example |
| 5 | Chain two skills into one workflow | Handoff and test evidence |
| 6 | Review risks, permissions, and human gates | Approval checklist |
| 7 | Review outcomes and choose next improvements | Short weekly review |

Do not measure progress by the number of skills collected. Measure it by repeatable outcomes, fewer errors, traceable evidence, and safe operation.

---

## 9. Sources and scope

This Atlas edition is based on:
- The user-provided *Muse Skills & Playbook* PDF (December 2026), used as a structural reference.
- Atlas repository documentation: `README.md`, `README.pt-BR.md`, `Muse/catalog/CATEGORY-MAP.md`, and the three workflow templates.
- The maintained Atlas skill inventory and import register.

The community figures in the category map are explicitly marked as a supplied snapshot, not independently verified counts. This playbook is an independent project and is not affiliated with or endorsed by Meta. Muse is a product of Meta; trademarks belong to their respective owners.

**Atlas Skills — curated instructions, documented workflows, human-controlled execution.**
