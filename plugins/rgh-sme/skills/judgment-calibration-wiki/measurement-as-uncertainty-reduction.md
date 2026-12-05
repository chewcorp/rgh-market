---
type: concept
title: Measurement as Uncertainty Reduction
description: >
  A measurement need only quantitatively reduce uncertainty for a decision, not eliminate it — so calibrated ranges and probabilities count as measurements.
sources:
  - title: "How to Measure Anything: Finding the Value of Intangibles in Business"
    resource: "How to Measure Anything (Douglas W. Hubbard), ch. 3"
---

**Measurement**: a quantitatively expressed reduction of uncertainty based on
one or more observations. Eliminating uncertainty is not required — a reported
number with no error bars is a red flag that it may not be an empirical
measurement at all; genuine measurements report ranges (e.g. "10%–18%, 95%
confidence interval"). The grounding is Shannon's information theory:
information is the amount of uncertainty a signal removes for a receiver with
some prior state of knowledge.

For decision purposes, treat probability as the observer's degree of belief
(the Bayesian interpretation): "85% chance we win the patent dispute" is a
measurement of a yes/no question. Subjective priors must still be internally
coherent (probabilities of exhaustive outcomes sum to ~100%) and track the
stated calibration record — someone always claiming certainty while
consistently wrong can be rejected on objective grounds, like a broken scale.

Using numbers does not automatically make something a valid measurement: a
"weighted score" built by multiplying ordinal ranks is technically invalid
arithmetic, and evidence that such scores improve decisions is non-existent or
negative. The test is whether uncertainty falls and the reduction is tied to a
decision — see [scorable forecast specification](scorable-forecast-specification.md)
and [calibrated forecast intervals](calibrated-forecast-intervals.md).
