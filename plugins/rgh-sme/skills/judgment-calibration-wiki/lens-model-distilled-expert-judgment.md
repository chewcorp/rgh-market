---
type: concept
title: Lens Model Distilled Expert Judgment
description: >
  Fitting a regression to an expert's own scenario judgments routinely outperforms the expert, because the formula applies the expert's implicit weights with perfect consistency.
sources:
  - title: "How to Measure Anything: Finding the Value of Intangibles in Business"
    resource: "How to Measure Anything (Douglas W. Hubbard), ch. 12"
---

Egon Brunswik's **Lens Model**: give experts data-described scenarios, collect
their judgments (admission recommendations, malignancy assessments), and fit a
best-fit regression to the experts' *own* judgments — no external ground truth
involved. The resulting formula routinely outperforms the expert it was modeled
on, because it applies the expert's implicit weighting scheme with perfect
consistency, which the expert cannot do unaided.

Seven-step process: identify participating experts; calibrate them if they give
probabilities; have them list the relevant factors (aim for ten or fewer);
generate 30–50 scenarios varying those factors; collect each expert's estimate
per scenario; regress factors (X) on estimates (Y); apply the coefficients to
real cases.

Measure the inconsistency being removed by inserting duplicate scenarios unknown
to the judge — experts forget repeats after dozens of intervening items, and
their re-answer variance reveals pure noise, typically **10%–20% of total
estimation error**, which the formula eliminates entirely (systematic bias
remains). Dawes's nuance: equal- or even randomly-weighted models nearly match
regression-optimized Lens Models — most of the gain comes from *having* a
consistent formula over the right factors, not from optimal weights — though
for large decisions the residual edge of optimization is worth the effort.
Nonlinear refinements (thresholds, logarithms, interactions with real-world
rationale, guarded against overfitting) can improve further. Validation example:
a Lens Model of revenue forecasts, tested against 16 held-back real products,
cut forecasting error 76% versus the experts and removed their systemic
overoptimism.

See [judgment consistency ceiling](judgment-consistency-ceiling.md) and
[simple models beating expert judgment](simple-models-beating-expert-judgment.md).
