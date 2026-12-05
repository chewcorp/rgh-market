---
type: concept
title: Rasch Judge Standardization
description: >
  Rasch models separate candidate ability from judge leniency and case difficulty, so pass/fail decisions no longer depend on which judge or case was randomly assigned.
sources:
  - title: "How to Measure Anything: Finding the Value of Intangibles in Business"
    resource: "How to Measure Anything (Douglas W. Hubbard), ch. 12"
---

**Invariant comparison**: if instrument A says X outperforms Y, instrument B
should agree — trivially true for physical scales, routinely violated in human
evaluation (A outscores B on one test, underscores on another; project managers
judged only by their own boss compete for one bonus pool on unequal footing).

Georg Rasch's 1961 solution predicts the probability a subject answers an item
correctly from item difficulty (share of the population getting it right) plus
subject ability (share of items they get right overall), combined as log-odds.
This lets even never-administered subject/item pairs be estimated with
computable error — in effect another form of calibration, since aggregated
hit rates at a predicted probability should match it.

Applied use: clinical-pathology certification assigned candidates random cases
and judges of varying difficulty and leniency, until the strongest predictor of
passing was *which judge and case you got*. Rasch-scoring judges, cases, and
candidates together predicts how a candidate would have performed with an
average judge and average case, removing judge/case variance from the decision.
The Lexile Framework applies the same machinery to standardize reader
proficiency and text difficulty on one scale (~20 million US students).

Use where evaluations arrive from different judges or different-difficulty
tasks and require a large set of *real* evaluations to calibrate against —
unlike the [Lens Model](lens-model-distilled-expert-judgment.md), hypothetical
scenarios do not suffice. See [trait-by-trait scoring](trait-by-trait-scoring.md).
