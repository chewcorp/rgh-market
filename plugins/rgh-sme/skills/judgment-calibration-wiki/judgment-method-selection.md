---
type: concept
title: Judgment Method Selection
description: >
  Match the debiasing method to the judgment task — calibration for quick estimates, Lens Models for repeated similar estimates, Rasch for multi-judge standardization, markets for tracked forecasts.
sources:
  - title: "How to Measure Anything: Finding the Value of Intangibles in Business"
    resource: "How to Measure Anything (Douglas W. Hubbard), ch. 13"
---

No single method dominates; fit determines choice (Hubbard, Exhibit 13.4):

- **Calibration training**: best for many quick, low-cost estimates; works with
  a single expert and gives immediate answers. The default first method —
  escalate only if information value justifies more machinery.
- **[Lens Model](lens-model-distilled-expert-judgment.md)**: best for many
  *repeated, similar-structure* estimates (e.g. assessing an investment
  portfolio) with the same input data each time; once built, gives instant
  answers without the original experts, even from purely hypothetical scenarios.
- **[Rasch](rasch-judge-standardization.md)**: standardizes scores from different
  experts or different tests; unlike Lens, requires a large set of *real*
  evaluations to calibrate against.
- **[Prediction market](prediction-market-aggregation.md)**: best for forecasts
  where tracking *how probability changes over time* matters; needs at least two
  active participants per claim and handles poorly a large number of claims
  needing fast answers (illiquid claims produce no usable price).

Rough reliability ranking underneath (Exhibit 12.5): unaided intuition →
organized-but-unstructured judgment → equal/z-score-weighted linear model →
Lens Model (~5% less error than experts) → fully objective historical model
(~30% less error). Compare any method against unaided expert judgment, never
against a perfect error-free standard.
