---
type: concept
title: ML Training Pipeline Monitoring SLIs
description: >
  A model training or retraining pipeline needs its own SLI vocabulary —
  covering input data health, processing throughput, and holistic run
  outcomes — distinct from serving-layer golden signals.
sources:
  - title: "Reliable Machine Learning: Applying SRE Principles to ML in Production"
    resource: "Reliable Machine Learning (Chen, Murphy, Parisa, Sculley, Underwood), ch. 9"
---

Training is often the easiest ML phase to monitor in a classic
[pipeline SLI](pipeline-sli-types.md) sense: the top-line metric is usually
**time from training start to a working model artifact**, and everything
below decomposes into freshness, completeness, and correctness checks on
the path to that artifact. These SLIs apply both to the full training job
and to upstream subcomponents (data landing zones, feature-preprocessing
chains before feature-store ingestion).

## Input data SLIs

- **Dataset size vs expected** — compare to the last run or an exogenous size
  signal; an unexpected 50% shrink is a strong bad event.
- **Raw vs derived feature parity** — some defects only appear when raw
  inputs are combined into derived features.
- **Data age distribution** — youngest/oldest record bounds, ideally as a
  histogram; watch for a few very old stragglers in distributed training
  data.
- **Cardinality and distribution drift** vs prior run or expectation.
- **Batch completeness** — for periodic batches, confirm yesterday's (or
  the target period's) data is finalized before training starts.
- **Streaming cadence** — arrival rate and processing-invocation frequency
  for online pipelines.
- **Access failure rate** — especially auth-related failures when data
  access is mediated.
- **Feature-store copy correctness** — verify data landed intact.

Prioritize monitoring on the model's most important features (the ones that
drive business outcomes), not every column equally.

## Processing SLIs

- Job counts and states (running, completed, failed, restarted).
- **Backlog size and age distribution** of unprocessed units.
- **Processing rate** (p50/p90/p99), compared week-on-week when seasonality
  matters (Saturday vs Friday).
- **Resource consumption** — total CPU, memory, and I/O to produce the
  model; nontrivial to measure but essential for bottleneck analysis.

## Holistic run SLIs

- Total run duration (absolute and vs prior runs).
- Output model size and file completeness.
- **Load-and-smoke-test** — can the artifact load and produce simple
  predictions?
- Separate-environment validation pass rate.
- **Production lead time** — time from training completion to production
  exposure, and which step (manual gate vs automation) dominates it.
- In-production exposure without unexpected harm to tracked business or use
  metrics.

Training runs also establish **baselines** later serving monitors compare
against; skipping baseline-quality checks here makes downstream [ML
prediction confidence SLIs](ml-prediction-confidence-as-sli.md) much harder
to interpret.

See [ML SLO separation of concerns](ml-slo-separation-of-concerns.md) for
how training-layer targets sit alongside serving- and business-outcome
layers.
