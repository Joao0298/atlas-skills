---
name: safe-n8n-whatsapp-automation
description: Design safe n8n and WhatsApp automations with idempotency, observability, secret storage, human handoff, and official platform routes. Use for business workflows and support agents.
category: Automation
---

# Safe N8N Whatsapp Automation

## When to use
Design safe n8n and WhatsApp automations with idempotency, observability, secret storage, human handoff, and official platform routes. Use for business workflows and support agents.

## Workflow
1. Map the manual process, owner, exceptions, and cost of error first.
2. Add deduplication, bounded retries, timeout, error queue, and alerts.
3. Keep secrets in an approved vault or connector; never request them in chat.
4. Use a dedicated number and official WhatsApp platform, identify the AI, support opt-out, and hand off sensitive cases.

## Human gates
Do not publish, spend money, change prices, send public messages, connect accounts or payouts, or process personal data without explicit human approval for the exact action.

## Evidence of completion
Return the artifact or decision, sources and dates where relevant, tests performed, measurable result, remaining risk, and the next decision. Do not claim success from a triggered job or an unverified assumption.
