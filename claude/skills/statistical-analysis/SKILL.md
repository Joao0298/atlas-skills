---
name: statistical-analysis
description: Plan and run statistical analysis with assumption checks, effect sizes, uncertainty and reproducible reporting. Adapted for Atlas from K-Dense scientific-agent-skills (MIT, pinned v2.72.0).
category: data
---

# Statistical Analysis

Source: https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/statistical-analysis
Attribution: Adapted from K-Dense-AI/scientific-agent-skills, Copyright (c) 2025 K-Dense Inc., MIT licence (see docs/imports/k-dense-scientific-agent-skills.md). Upstream scripts were not copied or executed; this is an Atlas adaptation.

## When to use
- Choosing tests/models, checking assumptions, interpreting p-values, effect sizes and confidence intervals.
- Reviewing an analysis for multiple comparisons, power, outliers and missing data.

## Workflow
1. State the question, estimand, data provenance and analysis plan before looking at outcomes.
2. Inspect distributions, missingness, outliers and dependence structure; record decisions.
3. Check assumptions for the chosen method; if violated, use a robust/non-parametric alternative and say why.
4. Report effect size with confidence interval, exact p-value, sample size and diagnostics, not significance alone.
5. Adjust or disclose multiple comparisons; separate confirmatory from exploratory findings.
6. Provide reproducible code/seed and a plain-language interpretation with limitations.

## Human gates
- No causal claim from observational data without explicit human review.
- No deletion of outliers or post-hoc test switching without recording the reason.

## Evidence
- Analysis plan, diagnostics, model output, effect sizes/CIs and reproducibility notes attached to the result.
