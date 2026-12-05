---
type: concept
title: Shared-Host Multitenancy
description: >
  Bin-packing many program replicas onto one machine pool saves fleet cost
  but creates noisy-neighbor failure modes when declared resource limits are
  wrong or isolation boundaries leak.
sources:
  - title: Software Engineering at Google
    resource: "Software Engineering at Google (Winters, Manshreck, Wright), ch. 27"
---

# Shared-Host Multitenancy

A one-machine-per-program fleet wastes capacity: job types outnumber machine
SKUs, machines take long to procure relative to demand growth (forcing
over-provisioning), and heterogeneous old-and-new hardware persists without
self-adaptation. The standard fix is **multitenancy**: declare each program's
CPU, RAM, and disk needs and let the [central compute
scheduler](central-compute-scheduler.md) **bin-pack** replicas across the
shared pool.

Multitenancy only works if **isolation holds** — if a replica's actual usage
stays within what it declared. When it doesn't (bug or organic growth),
neighbors suffer:

- **CPU overuse** causes contention and latency blips on co-located **serving**
  jobs — a local instance of [tail latency
  amplification](tail-latency-amplification.md) driven by shared hardware
  rather than fan-out.
- **RAM overuse** triggers kernel OOM kills or, on systems that allow it,
  disk-swap latency. Google chose **OOM-kill-and-migrate** over tolerating
  swap latency on serving tiers.

Other isolation leaks beyond CPU/RAM caps: conflicting dependency versions
between tenants, shared system resources (e.g. `/tmp`), and security boundaries
when sensitive data must not cross tenant lines.

**VMs** are the classical strong-isolation answer but carry full-OS overhead
and slow boot — a poor fit for small, short-lived batch jobs. That pushed
Borg's designers toward **containers**: cgroups (Google contributed to the
Linux kernel in 2007) plus chroot jails, bind mounts, and overlay filesystems
for filesystem isolation — lightweight enough for high churn. Isolation gaps
keep surfacing: PID-space exhaustion (default ~32,000 PIDs on Linux) was
discovered as an isolation failure in 2011, requiring per-replica process and
thread limits.

The scheduler's bin-packing assumes declared limits match reality. Human-supplied
replica counts and resource figures drift as programs grow until an outage
exposes that spike and failure slack were eaten by organic growth — another
reason automated rightsizing matters at fleet scale, even though the
measurement algorithms live outside this domain.

For stronger blast-radius control than shared-host bin-packing alone,
[cell-based isolation](cell-based-isolation.md) and y-axis functional splits
(e.g. separating [batch from serving](batch-vs-serving-jobs.md) traffic onto
different pools) reduce how often latency-sensitive and throughput-oriented
workloads share the same physical contention domain.
