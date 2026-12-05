---
type: concept
title: Asymmetric Forecast Costs
description: >
  When misses and false alarms have different consequences, evaluation and action thresholds should encode those costs without changing the underlying probability estimate.
sources:
  - title: Superforecasting
    resource: "Superforecasting (Philip E. Tetlock and Dan Gardner), ch. 12"
---

Standard accuracy scores often treat the two error directions equally. In
practice, failing to warn of an attack may cost far more than a false alarm, or
rejecting a good loan may cost less than accepting a default.

Specify the cost ratio before forecasts resolve. Keep calibration assessment
separate from the decision rule: estimate the event probability honestly, then
choose the action threshold that minimizes expected consequence. Do not distort
probabilities to force the desired action or reinterpret error costs after the
outcome.
