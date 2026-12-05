---
type: concept
title: API SLA as Documented Contract
description: >
  A service level agreement documents measurable quality objectives for
  specific API operations — availability, performance, security — and
  should be recorded explicitly when clients depend on or pay for guarantees.
sources:
  - title: Patterns for API Design
    resource: "Patterns for API Design (Zimmermann, Stocker, Lübke, Zdun, Pautasso), ch. 3"
---

Implicit quality expectations are a common source of integration failure.
An **SLA** is a structured, quality-oriented contract that identifies
which operation(s) it covers and contains at least one measurable
service-level objective — latency thresholds, availability percentages,
or security properties clients can rely on.

Document whether SLAs are internal-only or client-facing, formal or
informal, and what happens on violation (penalties, credits, escalation).
Choosing **no explicit SLA** is itself a documented decision — accepting
that client expectations may not match actual experience and that
differentiation via guaranteed QoS is deferred.

SLAs interact with [API rate limit and pricing
governance](api-rate-limit-and-pricing-governance.md) (limits should
reference guaranteed levels) and [operational requirements as
first-class](operational-requirements-as-first-class.md) — an SLA is how
nonfunctional requirements become testable commitments on a public
interface. Regulatory or legal obligations may mandate certain guarantees
regardless of commercial choice.

When an SLA exists, tie each objective to [fit criteria](fit-criterion.md)
and monitoring evidence so the documentation remains verifiable over
time.
