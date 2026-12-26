---
name: agent-evaluation
description: Benchmark AI agents with task suites, success criteria, failure taxonomy, regression tests, and cost/latency tracking. Use when an agent must prove it works repeatedly.
category: Development & Programming
---

# Agent Evaluation

## When to use
Benchmark AI agents with task suites, success criteria, failure taxonomy, regression tests, and cost/latency tracking. Use when an agent must prove it works repeatedly.

## Workflow
1. Define the task, expected output, limits, prohibited actions, and success criteria before testing.
2. Use representative tasks, edge cases, missing data, and adversarial instructions; score both outcome and process.
3. Separate generator and verifier where practical; require external evidence for consequential claims.
4. Measure pass^k across repeated runs, rework, latency, cost, verifier catch rate, and failure classes (context, tool, data, permission, execution).
5. Turn every material failure into a regression case; block release when critical authorization or safety cases regress.

## Human gates
Do not publish, spend money, change prices, send public messages, connect accounts or payouts, or process personal data without explicit human approval for the exact action.

## Evidence of completion
Return the artifact or decision, sources and dates where relevant, tests performed, measurable result, remaining risk, and the next decision. Do not claim success from a triggered job or an unverified assumption.
