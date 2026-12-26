---
name: security-review
description: Review code and systems for authentication, authorization, input handling, secrets, APIs, payments, and sensitive data. Use before release or after security-sensitive changes.
category: Security & Audit
---

# Security Review

## When to use
Review code and systems for authentication, authorization, input handling, secrets, APIs, payments, and sensitive data. Use before release or after security-sensitive changes.

## Workflow
1. Trace trust boundaries and data flows before reading implementation details.
2. Check auth, authorization, injection, SSRF, file handling, secrets, logging, and rate limits.
3. Prioritize exploitable findings with evidence and remediation.
4. Retest fixes and record accepted residual risk.

## Human gates
Do not publish, spend money, change prices, send public messages, connect accounts or payouts, or process personal data without explicit human approval for the exact action.

## Evidence of completion
Return the artifact or decision, sources and dates where relevant, tests performed, measurable result, remaining risk, and the next decision. Do not claim success from a triggered job or an unverified assumption.
