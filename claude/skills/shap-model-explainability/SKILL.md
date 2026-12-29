---
name: shap-model-explainability
description: Explain ML predictions with SHAP values, global and local, with correlation and causality caveats. Adapted for Atlas from K-Dense scientific-agent-skills shap (MIT, pinned v2.72.0).
category: data
---

# SHAP Model Explainability

Source: https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/shap
Attribution: Adapted from K-Dense-AI/scientific-agent-skills, Copyright (c) 2025 K-Dense Inc., MIT licence (see docs/imports/k-dense-scientific-agent-skills.md). Upstream scripts were not copied or executed.

## When to use
- Global feature importance, local prediction explanations, dependence and interaction checks.
- Auditing a model before a business, credit, health or fairness-sensitive decision.

## Workflow
1. Record model version, training data snapshot, feature definitions and prediction target.
2. Choose the explainer matching the model type; document background/reference data.
3. Report global importance with distributions, not only mean absolute values.
4. For local cases, show base value, contributions and the final prediction reconciled.
5. Check correlated features and leakage; SHAP attribution is not causal effect.
6. Test stability across seeds/samples and subgroups; flag unstable explanations.

## Human gates
- No automated adverse decision from SHAP alone; human review for fairness and legality.
- Do not present explanations to users that reveal sensitive proxies without review.

## Evidence
- Explainer type, background data, plots/tables, stability checks and caveats attached.
