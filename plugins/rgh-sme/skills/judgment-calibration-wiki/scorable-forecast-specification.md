---
type: concept
title: Scorable Forecast Specification
description: >
  A forecast becomes evaluable only when its outcome criteria, time horizon, and probability are explicit before resolution.
sources:
  - title: Superforecasting
    resource: "Superforecasting (Philip E. Tetlock and Dan Gardner), ch. 3"
---

Terms such as “significant,” “soon,” and “a serious possibility” preserve room
for incompatible interpretations. Once events unfold, forecasters can redefine
the outcome, extend the horizon, or reinterpret vague probability language.

Before accepting a forecast, specify the observable resolution condition, the
source that will determine it, the deadline, and a numerical probability.
Record edge cases and cancellation rules. Evaluate skill over many comparable
forecasts; one outcome cannot establish whether a stated probability was well
calibrated. This specification makes [Brier scoring](brier-score.md) and
[forecast postmortems](forecast-postmortems.md) possible.
