---
type: concept
title: ML Model Rollback and Fallback
description: >
  Model rollouts need a rehearsed fallback — usually reverting to a versioned
  binary or a simpler heuristic — because schema drift and cross-service version
  skew can make rollback harder than forward fix.
sources:
  - title: "Reliable Machine Learning: Applying SRE Principles to ML in Production"
    resource: "Reliable Machine Learning (Chen, Murphy, Parisa, Sculley, Underwood), ch. 9"
---

Every new-model rollout should assume failure and plan **fallback before
launch**, not after users complain. Two primary strategies:

1. **Roll back to a versioned model binary** — keep prior artifacts
   available and monitor which version is actually serving production.
   Rebuilding from old training data during an active outage is usually a
   bad idea (slow, untested, may reproduce the bug).
2. **Fall back to a simpler heuristic** — e.g. serve top-10 popular items
   instead of broken personalized recommendations; wrong for everyone but
   not catastrophically wrong.

## Rollback hazards

Rollback is not always symmetric with rollout:

- **Schema, format, or semantic changes** in databases, feature stores, or
  upstream feeds between releases can make reverting the model alone
  ineffective — or impossible without rebuilding the whole dependency
  stack. The same drift can block [roll-forward via
  retraining](ml-retraining-as-roll-forward.md) until the underlying data
  error is understood.
- **Feature transformation differences across versions** — e.g. one model
  defaulting missing pickup location to "last seen GPS" while another uses
  "closest saved location" — mean rolling back only the model while
  leaving feature-serving code on the new version creates inconsistent
  behavior. Partial rollback across "sides" of the system is especially
  dangerous.

Operational implication for [SLI measurement](service-level-indicator.md):
track not just model quality but **which model version is live**, whether
fallback heuristics activated, and whether business KPIs moved unexpectedly
during [pre-rollout validation](ml-model-pre-rollout-validation.md) or
after full exposure.
