---
type: concept
title: ML Model Pre-Rollout Validation
description: >
  Before exposing a new model to full production traffic, validate business
  impact and serving-path behavior through historical tests, canaries, and
  shadow traffic — each exposing different classes of rollout risk.
sources:
  - title: "Reliable Machine Learning: Applying SRE Principles to ML in Production"
    resource: "Reliable Machine Learning (Chen, Murphy, Parisa, Sculley, Underwood), ch. 9"
---

**Business validation** asks whether the model improves the metric the
business cares about — profit/loss curves, confusion matrices, comparison
to baseline — while accounting for noisy user behavior. Two questions matter:

1. Does the candidate beat the **baseline** (no model / heuristic)?
2. Does it beat the **current production model**?

The second requires both historical replay and direct head-to-head
comparison. Three rollout-validation patterns cover different failure modes:

## Preproduction / sandbox testing

Run candidate and incumbent models in parallel or sequence on held-out or
replay data without user exposure. Catches many quality regressions but
misses serving-path mismatches and real-traffic reactions.

## Canary exposure

Route a small slice of production traffic (often 1–5%) to the new model
while the incumbent serves the rest. Exposes real user behavior and
production load before full rollout; requires traffic-splitting
infrastructure (not always available). Overlaps with A/B testing when the
goal is comparative measurement, not just safety gating.

## Shadowing

Send production requests to the candidate model but **do not serve its
outputs to users**. Tests most of the serving stack — feature extraction,
latency, resource use — without user-visible risk. A hybrid variant sends
test payloads to both a local copy of the candidate and production,
surfacing feature-code and configuration drift between training and
serving environments.

Pre-rollout validation should tie back to [business KPI and model metric
traceability](business-kpi-model-metric-traceability.md): the same features
and KPIs monitored in development must still be observable through canary
or shadow exposure, or you cannot tell whether a rollout is safe before it
reaches everyone.

When validation fails, fall back using [ML model rollback and
fallback](ml-model-rollback-and-fallback.md) rather than pushing forward
without evidence.
