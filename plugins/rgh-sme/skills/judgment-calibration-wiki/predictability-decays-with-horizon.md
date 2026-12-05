---
type: concept
title: Predictability Decays with Horizon
description: >
  In complex systems, forecast accuracy usually deteriorates as the time horizon gives small uncertainties and intervening events more opportunity to compound.
sources:
  - title: Superforecasting
    resource: "Superforecasting (Philip E. Tetlock and Dan Gardner), ch. 1"
  - title: Observability Engineering
    resource: "Observability Engineering, 2nd ed. (Majors, Fong-Jones, Miranda), ch. 12"
---

The same target can be clocklike at a short horizon and cloudlike farther out.
Nonlinearity, changing agents, and uncertainty in initial conditions widen the
set of possible paths, so general domain knowledge does not support one fixed
claim of predictability.

Measure accuracy separately by horizon and state the horizon in every forecast.
Shorten it, widen probabilities, or decline to forecast when performance
approaches a naive baseline. Reassess as resolution nears and new evidence
reduces epistemic uncertainty.

A practitioner's rule of thumb for unseasonal extrapolation: a recent baseline
reliably predicts only about **4× forward** (one hour of burn data → four-hour
forecast) before seasonality and structural change dominate — longer lookaheads
need explicit historical context, at real computational cost (Observability
Engineering, 2nd ed., ch. 12).
