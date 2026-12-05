---
type: concept
title: Request Priority Shedding
description: A server-side overload response that categorizes incoming requests into priority tiers and rejects the lowest tiers first, preserving capacity for the traffic that matters most under saturation.
sources:
  - title: "Site Reliability Engineering"
    resource: "Site Reliability Engineering (Betsy Beyer, Chris Jones, Jennifer Petoff, Niall Richard Murphy), ch. 21"
  - title: "Building Secure and Reliable Systems"
    resource: "Building Secure and Reliable Systems (Adkins, Beyer, Blankinship, Lewandowski, Oprea, Stubblefield), ch. 8"
---

**Request priority shedding** is a server-side overload response: rather than treating all incoming requests as equally important once capacity runs out, the server classifies requests into priority tiers ahead of time and, under overload, rejects the lowest tiers first so the finite remaining capacity goes to the traffic that matters most.

## A Typical Tier Scheme

*   **Critical-plus:** essential production requests whose failure has severe consequences — shed only as an absolute last resort.
*   **Critical:** normal user-facing requests — the traffic the service exists to serve.
*   **Sheddable-plus:** non-urgent background operations that can tolerate delay or failure without direct user impact.
*   **Sheddable:** batch and low-priority traffic — the first and cheapest capacity to give up under load.

Under overload, the server rejects requests starting from the lowest tier upward (typically returning an explicit "unavailable" response) until remaining demand fits within available capacity, rather than degrading service quality uniformly across all traffic or, worse, collapsing entirely.

## Priority × Cost, Not Priority Alone

Tiers answer *what matters*; a shedding policy also needs *what it costs*. The server should define how many of each request type to shed from priority, cost, and current utilization jointly: each request type's cost (measured or empirically estimated in units comparable to utilization signals such as CPU and memory usage) determines how much capacity shedding it actually frees, so cost accounting must be economical but commensurable. Assigning priorities from business criticality of the request *and its dependents* keeps security-critical functions high even when they are expensive.

The same priority × cost ranking applies one level up, to whole features rather than request types: rank every feature by criticality and cost, then under constraint deliberately disable the infrequently used, least critical, or highest-cost capabilities and apply the freed resources to the important ones — controlled degradation with breakpoints chosen in advance instead of wherever the system happens to break first. A concrete instance: a TLS endpoint supporting both ECC and RSA can drop RSA private-key operations under pressure when ECC gives comparable security at lower per-connection cost, buying headroom for more connections out of the same CPU.

## Why Tiering Beats Uniform Degradation

Without tiers, a server under overload either serves everything slowly (risking the [queueing latency blow-up](mm1-queue-model.md) that pushes response times toward timeout for all requests) or fails requests indiscriminately regardless of importance. Tiering converts an undifferentiated capacity shortfall into a controlled trade: capacity is deliberately reallocated away from the traffic that can most afford to lose it, protecting the traffic that can't. This requires the classification to be assigned deliberately in advance (by the caller declaring its own priority, or by a policy applied at the server) — a server cannot infer priority from the request itself after the fact.

## Relationship to Other Overload Mechanisms

Priority shedding decides *what to reject*; it works alongside mechanisms that decide *when* to reject and *how to queue* what's accepted — see [adaptive client-side throttling](adaptive-throttling.md) for reducing load before it reaches the server, and [LIFO vs. FIFO queueing under overload](lifo-vs-fifo-queueing-under-overload.md) for how accepted-but-not-yet-processed requests should be ordered once a queue starts forming. More generally, tiered rejection is fixed-priority scheduling taken to its logical extreme — see [request scheduling policy selection](request-scheduling-policy-selection.md) for the fuller space of policies that decide serving order rather than outright rejection.
