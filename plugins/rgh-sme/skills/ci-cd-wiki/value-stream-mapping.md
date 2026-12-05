---
type: concept
title: Value Stream Mapping
description: >
  Tracing the full sequence of activities a change passes through from
  conception to production-delivered-value, used to locate where delivery time
  is actually being lost.
sources:
  - title: Continuous Delivery
    resource: "Continuous Delivery: Reliable Software Releases through Build, Test, and Deployment Automation (Humble, Farley), ch. 1"
  - title: Accelerate
    resource: "Accelerate: The Science of Lean Software and DevOps (Forsgren, Humble, Kim), foreword"
  - title: The DevOps Handbook (2nd ed.)
    resource: "The DevOps Handbook: How to Create World-Class Agility, Reliability, and Security in Technology Organizations (Kim, Humble, Debois, Willis, Forsgren), ch. 1"
---

# Value Stream Mapping

A value stream is the full sequence of activities required to take a feature,
change, or fix from initial conception through development, testing, and
deployment to the point it delivers value to users. Mapping it — listing each
stage a change actually passes through and measuring [process time versus queue
time](cycle-time.md) at each one — is how a team finds the actual bottleneck in
its delivery pipeline rather than guessing.

In software delivery the **technology value stream** is the path from a
business hypothesis accepted into development through user stories, code,
version control, integration, test, and deployment until the service runs in
production generating value and telemetry. Value is created only when services
run in production, so fast flow must pair with deployments that do not cause
outages or compliance failures.

Measure three things at each stage when mapping:

- **Lead time** — elapsed time from request to fulfillment (what customers
  experience).
- **Process time** — touch time only, excluding queue wait (see
  [cycle time](cycle-time.md)).
- **[Percent complete and accurate](percent-complete-and-accurate.md)** —
  how often downstream stages receive usable work without rework.

This is the diagnostic counterpart to [cycle time](cycle-time.md): cycle time
is the number that says something is slow; value stream mapping is how you
find out which stage is slow and why (e.g. waiting for a shared test
environment, a manual approval queue, or a slow [commit stage](commit-stage.md)).
Using value stream mapping to target queue times and handoff delays was a core success
factor in industry speed transformations, such as Nordstrom's 2011 shift from optimizing
for cost to speed.

Continuous improvement of the delivery process depends on repeating this
mapping regularly rather than treating the pipeline's stage boundaries as
fixed.
