---
type: concept
title: Monitoring Infrastructure Must Outrank What It Observes
description: The systems that collect, store, and serve telemetry must be designed to be more available and more scalable than the production services they monitor — otherwise the observability layer itself becomes a blind spot during the failures you most need visibility into.
sources:
  - title: "The DevOps Handbook: How to Create World-Class Agility, Reliability, and Security in Technology Organizations"
    resource: "The DevOps Handbook (Kim, Humble, Debois, Willis, Forsgren), ch. 14"
---

Adrian Cockcroft's formulation captures a design constraint that is easy to violate in practice: **monitoring is so important that the monitoring systems need to be more available and scalable than the systems being monitored.** If the metrics store, log router, or trace backend goes down when production is under stress, responders lose the very signals they need to diagnose the outage — and may not even notice that telemetry itself has failed until they try to look.

This requirement shows up concretely in [telemetry pipeline stages](telemetry-pipeline-stages.md) as **data resilience** (buffering, retry, HA/failover at every stage) and **pipeline control/observability** (the pipeline monitoring its own throughput and error rates). It also argues against treating observability infrastructure as a second-class dependency: the same rigor applied to a payment API — redundancy, capacity headroom, runbooks for the observability stack itself — applies here, because a monitoring outage during a production incident is not a minor inconvenience but a direct extension of the primary outage.

The constraint is distinct from [self-service telemetry access](self-service-telemetry-access.md), which is about removing human friction in reaching telemetry; this is about the underlying collection and storage layer staying up and keeping pace when the services it watches are failing or spiking.
