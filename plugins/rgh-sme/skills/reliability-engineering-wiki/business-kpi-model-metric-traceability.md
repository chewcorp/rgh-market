---
type: concept
title: Business KPI and Model Metric Traceability
description: >
  Business KPIs for an ML product must stay traceably connected to exported
  model and pipeline metrics from development through production — otherwise
  a model with good offline scores can still be operationally useless or
  worse than useless once serving begins.
sources:
  - title: "Reliable Machine Learning: Applying SRE Principles to ML in Production"
    resource: "Reliable Machine Learning (Chen, Murphy, Parisa, Sculley, Underwood), ch. 9"
---

An ML system can fail service-level management in two opposite ways:

- **Business insight without infrastructure insight** — stakeholders
  understand the KPI but cannot see whether the pipeline or model is
  healthy; outages look mysterious.
- **Infrastructure metrics without business insight** — latency and error
  rates look fine while predictions silently degrade business outcomes; this
  is arguably **worse than useless** because green dashboards hide harm.

The fix is continuous **traceability**: the same business KPI the model
exists to move (ETA accuracy for ride-hailing, approval quality for
lending, click-through on recommendations) must map to concrete exported
metrics at each layer — training inputs, feature availability in the
serving path, [prediction confidence](ml-prediction-confidence-as-sli.md),
and end-user outcome — so an engineer can follow a KPI miss backward
through the stack.

Practical rules from production ML SRE practice:

- Keep the model's business goal explicit when choosing which signals
  become [SLIs](service-level-indicator.md).
- When monitoring [data integrity in
  pipelines](pipeline-sli-types.md), prioritize features that drive the
  business KPI (e.g. pickup location for an ETA model must be present and
  correct end-to-end).
- Explainability tooling (LIME/SHAP, logged prediction summaries) is often
  too expensive for continuous production use; narrow stakeholder
  conversations to what they actually need to trust — then build targeted
  monitoring for that slice rather than full-model explanations by default.

This traceability layer is the third axis in [ML SLO separation of
concerns](ml-slo-separation-of-concerns.md): serving SLIs and training
[pipeline SLIs](pipeline-sli-types.md) only matter if they connect to the
business-outcome target that should anchor the whole set.
