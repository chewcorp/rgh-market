---
type: concept
title: Outside-View Reference-Class Forecasting
description: >
  Reference-class forecasting starts from outcomes of comparable cases before making disciplined adjustments for case-specific evidence.
sources:
  - title: Thinking, Fast and Slow
    resource: "Thinking, Fast and Slow (Daniel Kahneman), ch. 23"
  - title: "SDAD: Spec-Driven Agentic Development for the AI-Native SDLC"
    resource: "SDAD (Nguyen, Nguyen), ch. 12"
---

The inside view constructs a forecast from the details and plan of the current
case. The outside view first asks how cases of this kind usually turn out. Its
baseline represents delays, failures, and interactions that cannot be named in
advance but repeatedly affect members of the reference class.

Apply the method in three steps:

1. Choose the closest defensible reference class without defining it around the
   desired answer.
2. Obtain the distribution of actual outcomes and use it as the baseline.
3. Adjust only for case-specific evidence that predicts a systematic difference
   from that class, with smaller adjustments when evidence is weak.

The reference class locates the ballpark; it need not make the case identical
to its peers. When decomposing a problem, use the outside view to ground the
factors in a [Fermi decomposition](fermi-decomposition.md), rather than letting
an internally coherent plan supply every estimate.

Where no reference class exists yet, **manufacture one with a bounded
calibration pass**: run a rehearsal on representative slices of the work to
empirically measure throughput, resource demand, and verification-loop behavior
under realistic conditions — Royce's "do it twice" reframed as
evidence-generating rehearsal rather than duplicate implementation. Its product
is measured performance plus surfaced ambiguity, which anchors the full-scale
forecast in observation instead of plan coherence (SDAD, ch. 12).
