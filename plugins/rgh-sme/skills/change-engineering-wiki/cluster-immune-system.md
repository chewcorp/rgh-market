---
type: concept
title: Cluster Immune System
description: >
  Wire production monitoring directly into the release process so a release
  that degrades a user-facing metric outside its expected range rolls back
  automatically.
sources:
  - title: "The DevOps Handbook"
    resource: "The DevOps Handbook: How to Create World-Class Agility, Reliability, and Security in Technology Organizations (Kim, Humble, Debois, Willis, Forsgren), ch. 12"
---

# Cluster Immune System

A cluster immune system extends a [canary release](canary-release.md) by
closing the loop between production monitoring and the release process:
instead of a human judging each promotion stage, the release automation
watches a user-facing performance metric with a predefined expected range
(e.g. new-user conversion holding at its historical 15–20% norm) and rolls
back automatically when the metric deviates.

Why this catches what tests miss: some defects are invisible to automated
verification but obvious in user behavior — a CSS change that silently
hides a critical page element passes every functional test while tanking
conversion. The immune system treats the user population itself as the
sensor, which shortens detection and response time for degraded
performance to whatever the metric window allows rather than however long
a human takes to notice.

This only works on top of a staged rollout: there must be a small exposed
population whose metrics can diverge from the unexposed rest, and a
rollback path fast enough that the automatic decision is worth acting on.
The release-decision logic is yours to own here; the telemetry plumbing
it reads belongs to observability — see [canary metric
selection](canary-metric-selection.md) for choosing metrics that actually
discriminate a bad release from noise.
