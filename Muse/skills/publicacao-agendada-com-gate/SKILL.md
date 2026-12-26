---
name: publicacao-agendada-com-gate
description: Prepare and schedule content with explicit approval, idempotency, duplicate prevention, and truthful publication status.
---

# Publicação agendada com gate

## Trigger
Use when preparing, scheduling, or publishing social or marketing content.

## Inputs
- Draft, channel/account, target date/time, timezone, media, and campaign reference.
- Approval identity and permitted action scope.
- Platform API status and idempotency key.

## Procedure
1. Prepare a draft and validate format, links, media rights, claims, and destination.
2. Show the exact content, account, channel, timing, and expected action for approval.
3. Require explicit approval for the exact version and destination; edits invalidate prior approval.
4. Check queue state and platform status before scheduling.
5. Generate a stable idempotency key from content version, account, channel, and scheduled slot.
6. Submit only through supported platform APIs or approved schedulers.
7. Persist the returned job/post ID and authoritative status.
8. On timeout or uncertain response, query status before retrying; never blindly resubmit.
9. Report distinct states: draft, awaiting approval, scheduled, publishing, published, failed, or unknown.
10. Keep proof such as platform response, timestamp, and canonical post URL.

## Required evidence
Approved content hash/version, approver, destination, schedule/timezone, idempotency key, platform job ID, and final status evidence.

## Verifier checklist
- [ ] Approval matches exact content and destination.
- [ ] Duplicate check and idempotency are active.
- [ ] Retry logic checks status first.
- [ ] Timezone is explicit.
- [ ] Published status has platform evidence.
- [ ] Failure/unknown is never described as success.

## Approval gates
Never publish, boost, purchase ads, spend money, or change account settings without explicit approval. No approval may be inferred from silence or a prior unrelated approval.

## Origin
Original Atlas procedure. Platform-specific integrations must follow current official API terms.
