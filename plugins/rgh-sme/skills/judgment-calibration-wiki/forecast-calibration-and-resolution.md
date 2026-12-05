---
type: concept
title: Forecast Calibration and Resolution
description: >
  Forecast quality requires both probabilities that match observed frequencies and forecasts that discriminate among cases.
sources:
  - title: Superforecasting
    resource: "Superforecasting (Philip E. Tetlock and Dan Gardner), appendix"
  - title: Superforecasting
    resource: "Superforecasting (Philip E. Tetlock and Dan Gardner), ch. 3"
---

Calibration asks whether events assigned a probability occur at roughly that
frequency over many comparable forecasts. Resolution asks whether forecasts
move away from the base rate and distinguish outcomes that occur from those that
do not. Predicting the base rate every time can be well calibrated yet
uninformative; extreme predictions can discriminate sharply yet be badly
calibrated.

Evaluate both dimensions against an explicit naive baseline. Improving one by
reflexively correcting the latest error can damage the other, so treat misses
and false alarms as opposing errors to be reduced together. This requires
[granular probability language](granular-probability-language.md) and repeated,
scorable forecasts rather than memorable anecdotes.

Measure the joint result with a proper scoring rule such as the
[Brier score](brier-score.md), then compare it with a naive forecast on the same
questions. Raw scores across different question sets are not comparable because
forecast difficulty changes the attainable score.
