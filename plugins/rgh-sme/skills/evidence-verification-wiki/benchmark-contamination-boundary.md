---
type: concept
title: Benchmark Contamination Boundary
description: >
  Time-based exclusion reduces training-data leakage only relative to a stated model cutoff and must be renewed as models and source corpora change.
sources:
  - title: Assisting in Writing Wikipedia-like Articles From Scratch with Large Language Models
    resource: "Assisting in Writing Wikipedia-like Articles From Scratch with Large Language Models (Shao et al.), full paper, pp. 1–27"
---

A benchmark built from material created or heavily revised after a model's
training cutoff makes memorisation less likely, not impossible. The protection
depends on the accuracy of cutoff knowledge, the provenance of the model's
training data, and the benchmark remaining newer than later models.

State the temporal boundary as part of the evaluation claim and repeat the
construction as the evaluated population changes. Treat leakage mitigation as
a scoped control, not proof that a task measures research from scratch; apply
[training-data provenance checks](training-data-provenance-check.md) where
possible.
