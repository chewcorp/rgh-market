---
type: concept
title: Environment-Based vs. Application-Based Release Patterns
description: >
  Two combinable families of release technique — routing traffic between
  environments or cohorts at the infrastructure layer versus exposing features
  selectively inside the application via configuration — both implementing
  deploy-vs-release decoupling at different depths.
sources:
  - title: The DevOps Handbook (2nd ed.)
    resource: "The DevOps Handbook: How to Create World-Class Agility, Reliability, and Security in Technology Organizations (Kim, Humble, Debois, Willis, Forsgren), ch. 12"
  - title: Continuous Delivery
    resource: "Continuous Delivery: Reliable Software Releases through Build, Test, and Deployment Automation (Humble, Farley), ch. 10"
---

# Environment-Based vs. Application-Based Release Patterns

Once [deploy and release are decoupled](deploy-vs-release.md), two broad
pattern families implement the release half of that split. They combine
freely — a team might deploy via [blue-green
deployment](blue-green-deployment.md) and still gate individual features with
[feature toggles](feature-toggle.md).

## Environment-based patterns

Multiple production-capacity environments (or traffic-routed cohorts within
one environment) exist; only one serves live customer traffic at a time, or
only a subset does during a progressive rollout. **Release** is a traffic
cutover — load-balancer configuration, DNS, or routing rules — rather than a
new deployment. The application code itself needs little or no change to
support selective exposure.

Examples in this bundle:

- [Blue-green deployment](blue-green-deployment.md) — two full environments,
  switch all traffic at once.
- [Canary release](canary-release.md) — progressively promote through
  successively larger server groups or customer fractions.
- [Cluster immune system](cluster-immune-system.md) — wire canary telemetry
  directly into automatic rollback.

Because release is an infrastructure act, operations tooling owns most of the
mechanism; developers focus on keeping deployments safe and
[backward-compatible](backward-compatible-schema-migration.md) when old and
new versions run concurrently.

## Application-based patterns

The running application itself decides which users see which functionality,
via configuration the deployment pipeline places but does not need to
re-run for every exposure change. **Release** is flipping configuration
(feature flags, gatekeeper rules) while the deployed binary stays put.

Examples in this bundle:

- [Feature toggle](feature-toggle.md) — per-feature on/off and segment
  targeting without redeploying.
- [Dark launching](dark-launching.md) — execute new code paths on real
  production traffic with results discarded until exposure is intentional.

These require developer involvement in the implementation (conditional
code paths, toggle infrastructure) but give per-feature control that
environment switching alone cannot provide — including progressive exposure
(internal employees → 1% of customers → full base) without maintaining
multiple full software versions.

## Choosing and combining

Environment-based patterns suit "swap the whole running version" releases
with minimal application change. Application-based patterns suit long-lived
features merged continuously behind flags, graceful degradation under load,
and [A/B testing via release routing](ab-testing-via-release-routing.md).
Decoupling deployment from release also removes the need for off-hours
deployments: technical deploys can happen during business hours while product
owners choose customer-facing exposure timing separately.
