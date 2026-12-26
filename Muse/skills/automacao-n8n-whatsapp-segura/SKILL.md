---
name: automacao-n8n-whatsapp-segura
description: Design safe n8n and WhatsApp workflows with idempotency, secret management, official integrations, human handoff, and auditable controls.
---

# Automação n8n e WhatsApp segura

## Trigger
Use when designing, reviewing, testing, or operating n8n messaging workflows.

## Inputs
- Workflow export, n8n version, provider/API, event schema, and business rules.
- Credential references (never credential values), opt-in/opt-out policy, and handoff rules.
- Test numbers, sandbox, and permitted actions.

## Procedure
1. Map triggers, nodes, data flows, retries, error paths, and external side effects.
2. Prefer WhatsApp Business Platform or an explicitly approved official provider integration.
3. Store credentials in the platform's secret/credential vault; redact tokens from logs and exports.
4. Validate webhook signatures where supported and validate payload schema.
5. Add idempotency using provider message/event IDs and durable deduplication storage.
6. Add rate limits, bounded retries with backoff, dead-letter handling, and observability.
7. Enforce consent, opt-out, quiet hours, and message-template rules applicable to the provider.
8. Add human handoff for uncertainty, complaints, sensitive requests, and low-confidence responses.
9. Test with synthetic data and sandbox numbers; verify no duplicate sends on retries.
10. Record message IDs, status callbacks, and audit trail without retaining unnecessary personal data.

## Required evidence
Workflow diagram/export, redacted configuration, provider/API references, test traces, deduplication tests, handoff tests, and operational runbook.

## Verifier checklist
- [ ] Official/approved provider and API terms confirmed.
- [ ] Secrets are vaulted and redacted.
- [ ] Idempotency prevents duplicate sends.
- [ ] Opt-in and opt-out are enforced.
- [ ] Human handoff and failure paths work.
- [ ] Tests use sandbox/synthetic data.
- [ ] Logs minimize personal data.

## Approval gates
Never ask for secrets in chat. Sending real messages, importing contacts, changing templates, or activating production requires explicit approval. Prefer official platform APIs; avoid unsupported scraping or session hijacking.

## Origin
Original Atlas procedure. Provider-specific requirements must be verified against current official documentation.
