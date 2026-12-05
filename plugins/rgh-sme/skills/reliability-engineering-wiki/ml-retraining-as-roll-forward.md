---
type: concept
title: ML Retraining as Roll-Forward
description: >
  Retraining builds a new model to replace a bad one — functionally a
  roll-forward rather than a rollback — and is a poor tactical outage fix
  unless validation automation and data changes make the new artifact
  trustworthy quickly.
sources:
  - title: "Reliable Machine Learning: Applying SRE Principles to ML in Production"
    resource: "Reliable Machine Learning (Chen, Murphy, Parisa, Sculley, Underwood), ch. 9"
---

When a production model misbehaves, teams often reach for **retraining** —
build a fresh model hoping it fixes the problem. Operationally this is
**roll-forward**: you advance to a new artifact instead of reverting to a
known-good one (see [ML model rollback and
fallback](ml-model-rollback-and-fallback.md)).

Retraining fits when rollback cannot work or when infrastructure favors
forward motion, but it has predictable drawbacks:

1. **Same data, same behavior** — retraining on an unchanged corpus usually
   reproduces the same failure mode.
2. **Latency** — a full training cycle is often too slow for tactical
   outage response; periodic automatic retraining (when affordable) makes
   roll-forward more viable by keeping fresh candidates ready.

Workarounds for (1) require **changing the training input**: new data,
removing bad rows, adding missing coverage, shifting the date range, or
adjusting sample weights. Even then, retraining can make things worse — a
model trained heavily on holiday traffic may behave radically differently
on normal days — so without automated validation (see [ML model pre-rollout
validation](ml-model-pre-rollout-validation.md)) you pay compute and
engineer time for an uncertain outcome.

Use retraining as a deliberate roll-forward with [training pipeline
monitoring SLIs](ml-training-pipeline-monitoring-slis.md) and validation
gates; use versioned rollback for immediate user-impact containment.
