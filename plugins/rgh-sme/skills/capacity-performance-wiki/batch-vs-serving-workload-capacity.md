---
type: concept
title: Batch vs. Serving Workload Capacity
description: Batch and serving compute jobs optimize for different capacity metrics and lifecycles — aggregate throughput and completion time versus per-request latency and long-lived warm state — so they need different sizing, scheduling, and purchasing assumptions.
sources:
  - title: "Software Engineering at Google"
    resource: "Software Engineering at Google (Titus Winters, Tom Manshreck, Hyrum Wright, eds.), ch. 27"
---

Managed-compute fleets mix two workload classes whose capacity goals diverge enough that treating them as one sizing problem produces wrong answers.

## Batch Workloads

**Batch jobs** are run-to-completion tasks — log analysis, ML training, large backfills — typically framed as MapReduce-style or queue-driven pipelines. Their capacity question is **how fast the whole job finishes** (aggregate throughput over the dataset), not how any single unit responds. They are **short-lived** (minutes to hours), restarted mainly on new releases or failure, and tolerate restarts if work is re-chunked dynamically rather than pinned to specific workers.

Horizontal scale shows up directly in batch capacity math: work that would take one machine days can finish in minutes when sharded across hundreds of workers, provided the processing architecture assigns work in fine enough chunks that losing a worker bounds lost progress rather than stalling the job.

## Serving Workloads

**Serving jobs** run indefinitely, handling incoming requests against prebuilt state (search indexes, API frontends). Their capacity question is **per-request latency** under steady offered load, not total documents processed per hour. They are **long-lived**, restarted on releases or platform events, and therefore pay **startup cost** more often — warm caches, connection pools, and loaded indexes mean serving instances frequently have longer boot times than ephemeral batch workers.

Serving is often naturally failure-resistant at the request grain: individual requests are already dynamically load-balanced across a cluster. Capacity planning still breaks when serving holds **non-reconstructible local state** (a leader with in-memory tables, fixed hostname coupling, or static shard assignment) — those patterns reintroduce batch-like "lose the worker, lose the shard" constraints and need explicit headroom or replication design.

## Capacity Planning Consequences

| Dimension | Batch | Serving |
| :--- | :--- | :--- |
| Primary metric | Job completion time / aggregate throughput | Per-request latency (especially tail) |
| Typical lifetime | Minutes–hours | Days–months between restarts |
| Startup sensitivity | Lower (cold worker cheap if work is re-assignable) | Higher (warm state amortized over long uptime) |
| Scheduling priority | Often deferrable / low priority when idle capacity exists | Usually latency-sensitive / higher priority |
| Scale-out unit | Parallel work chunks | Request-level or connection-level load spread |

This is the workload-level expression of the [throughput vs. latency trade-off](throughput-vs-latency-tradeoff.md): batch tuning pushes utilization and amortized overhead; serving tuning preserves queueing headroom and warm state. The two classes also land on different points of the [compute purchasing model spectrum](compute-purchasing-model-spectrum.md) — interruptible spot capacity for fault-tolerant batch, persistent warm instances for latency-sensitive serving — and need different signals in [automated rightsizing](automated-rightsizing-at-scale.md) because batch and serving expose incompatible utilization profiles to the same autoscaler policy.
