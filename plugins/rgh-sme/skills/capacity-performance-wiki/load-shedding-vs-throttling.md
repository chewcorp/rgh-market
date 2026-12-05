---
type: concept
title: Load Shedding vs. Throttling
description: Two complementary server-side overload responses — rejecting excess requests outright versus delaying responses to slow clients down — chosen by whether freed capacity or a reduced arrival rate is what the system needs most.
sources:
  - title: "Building Secure and Reliable Systems"
    resource: "Building Secure and Reliable Systems (Adkins, Beyer, Blankinship, Lewandowski, Oprea, Stubblefield), ch. 8"
---

When load exceeds capacity, a server without a planned response degrades chaotically — it breaks wherever it happens to be weakest, which is rarely where it is safest. Two preprogrammed mechanisms give it controlled breakpoints instead:

*   **Load shedding** returns errors for excess requests rather than serving them. Its objective is to stabilize the component at maximum load: serving errors for the excess keeps the rest of the component's capacity available, whereas crashing (or queueing without bound) makes *all* of its capacity unavailable and shifts the full load elsewhere — the classic trigger of a cascading failure. Shedding frees server resources immediately, even before load reaches 100%, so they can go to more valuable work.
*   **Throttling** delays the present operation — waiting before processing a request or before sending its response — to postpone the client's *future* operations. This only reduces arrival rate if clients send requests sequentially (each client waits for its outstanding request before sending the next), in which case added latency directly translates into fewer requests per second and the resources saved during wait times can be redirected.

Both need the same two inputs to select *which* requests to act on: request priority (business criticality, with security-critical functions ranked high) and request cost measured in the same units as server utilization (CPU, possibly memory) — see [request priority shedding](request-priority-shedding.md). Both also need utilization-based triggers that fire early: controls that activate too late end up dropping or delaying the high-priority requests they were meant to protect.

Two operational consequences follow. First, shedding and throttling policies must be retuned whenever the serving substrate changes capacity — after a failover to a smaller alternative component, the same thresholds that were safe on the full fleet will over-admit. Second, the system should record its current degradation level (how much it is shedding or throttling, self-imposed or directed): that signal is what lets operators evaluate remaining global capacity and user impact during the event, and the effectiveness of the mechanism afterwards.
