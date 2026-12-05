---
type: concept
title: Four-Resource Throughput Ceiling
description: Every server's request rate is capped by the tightest of its four physical resources — CPU, memory, network, disk — computable as resource bandwidth divided by per-request cost.
sources:
  - title: "Patterns of Distributed Systems"
    resource: "Patterns of Distributed Systems (Unmesh Joshi), ch. 1, Why Distribute?"
---

Every server's capacity to process requests is ultimately bounded by four physical resources: **CPU, memory, network, and disk**. The raw ceiling for any one resource is simple division — resource bandwidth divided by per-request cost. The worked example: at 1 Gbps of network bandwidth, 1 KB records cap throughput at roughly 125,000 requests per second, while 5 KB records cap it at roughly 25,000 — the same pipe carries five times fewer requests once each request costs five times the bytes.

The raw figure is an upper bound, not an achievable rate. The software layer handling concurrent reads, writes, and transactions consumes part of the same budget, so disk bandwidth, for instance, imposes a raw ceiling that the storage engine's own coordination overhead then reduces further. CPU behaves the same way: once saturated, excess requests do not vanish — they [queue](littles-law.md), and queueing time compounds, degrading throughput and user-visible latency exactly when the system most needs to serve more users. Memory is the subtlest of the four: storage engines use indexes and data structures precisely to avoid loading all data into memory, but a shift in request pattern (e.g. every user suddenly scans a year's history) can push memory to its limit without any change in request rate.

The capacity implication is that no single-machine tuning escapes this arithmetic for long: the only structural fix is to divide the work across multiple servers so each gets physically separate CPU, memory, network, and disk. That fix is [horizontal scaling](horizontal-vs-vertical-scaling.md), and which resource is currently tightest is identified from the [resource perspective](resource-vs-workload-perspectives.md) — then relieving it merely moves the constraint to the next resource per [the law of bottlenecks](law-of-bottlenecks.md).
