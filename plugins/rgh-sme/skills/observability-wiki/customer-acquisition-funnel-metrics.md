---
type: concept
title: Customer Acquisition Funnel Metrics
description: Business-layer telemetry is most useful when organized around the sequential steps a customer takes toward a purchase or conversion goal, so each stage can be instrumented, compared across deployments, and checked for regressions independently.
sources:
  - title: "The DevOps Handbook: How to Create World-Class Agility, Reliability, and Security in Technology Organizations"
    resource: "The DevOps Handbook (Kim, Humble, Debois, Willis, Forsgren), ch. 14"
---

Within the **business** layer of [telemetry definition and scope](telemetry-definition-and-scope.md), one productive organizing frame is the **customer acquisition funnel** — the theoretical sequence of steps a user takes toward a purchase or signup (e.g. time on site → product link clicks → cart additions → completed orders). Instrumenting each stage separately turns a monolithic "are sales down?" question into a diagnosable chain: a drop at checkout means something different from a drop at first page load.

Funnel stages are often described informally by progression labels — "tire kickers," "active users," "engaged users," "deeply engaged users" — and each stage should produce metrics that are [actionable](actionable-vs-vanity-metrics.md): if a stage's metric moves, someone should know what to investigate or change. Tracking user sentiment in community forums after deployments (e.g. excitement or complaint spikes in post-release discussion) is a qualitative complement to quantitative funnel metrics — both can reveal unintended side effects of a release before revenue numbers move.

Funnel metrics also pair naturally with [overlaying deployment markers on metric graphs](deployment-markers-and-settling-period.md): because most production issues trace to recent changes, seeing funnel-stage metrics with deployment events overlaid makes it obvious when a release affected conversion at a specific step rather than requiring a separate correlation hunt.
