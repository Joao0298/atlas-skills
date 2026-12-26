---
name: supabase-postgres-best-practices
description: Design and optimize PostgreSQL and Supabase schemas, indexes, queries, RLS, migrations, and performance. Use for production data layers.
category: Database & Infrastructure
---

# Supabase Postgres Best Practices

## When to use
Design and optimize PostgreSQL and Supabase schemas, indexes, queries, RLS, migrations, and performance. Use for production data layers.

## Workflow
1. Model constraints and relationships in the database, not only in app code.
2. Index from measured query patterns and verify with explain plans.
3. Enable and test row-level security for every exposed table.
4. Use reversible migrations, backups, and staging verification.

## Human gates
Do not publish, spend money, change prices, send public messages, connect accounts or payouts, or process personal data without explicit human approval for the exact action.

## Evidence of completion
Return the artifact or decision, sources and dates where relevant, tests performed, measurable result, remaining risk, and the next decision. Do not claim success from a triggered job or an unverified assumption.
