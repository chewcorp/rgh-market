---
type: concept
title: Liveness vs. Readiness Probes
description: Liveness probes decide whether a process must be restarted, while readiness probes decide whether it should receive traffic, and conflating the two turns a temporarily overloaded process into a crash loop.
sources:
  - title: "Release It!: Design and Deploy Production-Ready Software, 2nd Edition"
    resource: "Release It!: Design and Deploy Production-Ready Software, 2nd Edition (Michael T. Nygard), ch. 8"
---

A process should expose two distinct health endpoints because "alive" and "ready to serve" demand opposite responses. A **liveness** probe (`/health/live`) answers whether the process is running at all — a failed liveness check means the supervisor should kill and restart it. A **readiness** probe (`/health/ready`) answers whether the process can currently accept work — a failed readiness check means the load balancer should stop routing to it, but the process itself should be left alone to recover.

Conflating them is the failure mode: a process that is alive but temporarily saturated (long GC pause, full queue, downstream stall) fails a single combined check, gets restarted, loses its warm state, and re-enters rotation still saturated — a restart loop that converts a transient overload into sustained unavailability. Separate probes let the saturated process shed load via readiness while staying alive to drain.

Both probes are instances of the general principle behind [debug endpoints for runtime introspection](debug-endpoints-for-runtime-introspection.md): the process exposes its internal operational state to external inspection without altering its own behavior. Keep each probe cheap and side-effect-free — a probe that does real work can itself become the load that tips an overloaded process over. See [adaptive liveness detection vs. fixed timeouts](adaptive-liveness-detection-vs-fixed-timeouts.md) for how the caller's timeout and scoring policy around these signals trades detection speed against false positives.
