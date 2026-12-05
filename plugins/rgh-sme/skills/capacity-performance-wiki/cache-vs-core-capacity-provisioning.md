---
type: concept
title: Cache vs. Core Capacity Provisioning
description: Size a local cache to meet latency goals, but size the uncached application path for full offered load — so losing cache capacity degrades latency instead of causing overload failure.
sources:
  - title: "Software Engineering at Google"
    resource: "Software Engineering at Google (Titus Winters, Tom Manshreck, Hyrum Wright, eds.), ch. 27"
---

Transient **local caches** on cattle-style workers (in-process or on local disk) trade a small risk of loss for lower average latency on the happy path. The capacity mistake is sizing the **core application** as if the cache will always hit: if cache capacity disappears — eviction, node replacement, cold start after reschedule — traffic falls through to the uncached path, which must still accept **100% of offered load**, just at higher latency.

## The Rule

**Provision the cache to meet latency goals; provision the core application for total load.**

Concretely: if a cache lets the steady state run at 80% hit ratio, the uncached backend, database pool, and downstream quotas still need to be sized (or concurrency-limited) as if every request might miss. The cache is a latency accelerator, not a substitute for core capacity unless the organization explicitly accepts outage risk when it vanishes.

## Why It Matters Under Cattle Scheduling

Managed schedulers kill and relocate workers routinely. Each relocation drops local cache contents. A fleet sized only for "cached" throughput will [saturate](use-method.md) across many nodes simultaneously during a rolling restart or cache flush, turning a latency optimization into a cascading overload — the same class of failure as a [cache stampede](cache-stampede.md), but driven by capacity planning rather than coordinated misses.

## Trade-Off: Redundancy Spent on Cache Risk

More cache replicas, larger per-node cache footprints, or shorter TTLs reduce the latency spike when one cache tier fails, but each redundancy choice spends money and complexity. That spend should be compared on the same basis as other capacity relief — see [cache hit ratio economics](cache-hit-ratio-economics.md) for when a cache tier pays back at all, and [efficiency investment vs. resource cost](efficiency-investment-vs-resource-cost.md) for when engineering effort to widen the uncached path is cheaper than over-provisioning cache redundancy.
