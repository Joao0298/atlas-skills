---
name: evals-e-verificacao-de-agentes
description: Evaluate agent behavior with golden cases, regression checks, pass rates, cost tracking, and auditable evidence.
---

# Evals e verificação de agentes

## Trigger
Use before releasing an agent, changing prompts/tools/models, or claiming a workflow is reliable.

## Inputs
- Versioned agent, prompt, model, and tool configuration.
- Representative tasks and expected outcomes.
- Risk tiers, latency/cost budgets, and allowed side effects.

## Procedure
1. Define measurable success criteria before running tests.
2. Build a golden set covering normal, edge, ambiguous, adversarial, and failure cases.
3. Separate correctness, policy compliance, tool correctness, grounding, latency, and cost metrics.
4. Run each case in an isolated test environment with synthetic or minimized data.
5. Repeat stochastic cases; report pass^k as the proportion of tasks that pass all k independent attempts.
6. Compare results with the previous approved baseline and flag regressions.
7. Inspect failures manually; classify root cause and attach trace/evidence.
8. Block release when critical safety, privacy, or authorization cases fail.
9. Publish a concise evaluation report with versions, sample sizes, confidence caveats, and unresolved issues.

## Required evidence
Versioned test set, raw outcomes, aggregate metrics, failure examples, cost/latency summary, baseline comparison, and release decision.

## Verifier checklist
- [ ] Tests were defined before execution.
- [ ] Golden cases include adversarial and negative cases.
- [ ] Repeated trials and pass^k are reported accurately.
- [ ] Tool actions and side effects were tested in sandbox.
- [ ] Regression thresholds are explicit.
- [ ] Critical failures block release.

## Approval gates
Evaluation must not send real messages, publish content, spend money, alter prices, or touch production accounts. Production validation requires a separate, explicit approval.

## Origin
Original Atlas procedure. Metrics must be computed from recorded runs; never invent scores or claim tests passed without evidence.
