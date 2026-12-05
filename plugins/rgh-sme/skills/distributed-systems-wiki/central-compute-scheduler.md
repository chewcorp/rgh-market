---
type: concept
title: Central Compute Scheduler
description: >
  A fleet-wide control plane that knows every machine, places work
  automatically, and reallocates it when nodes fail — replacing manual
  sign-up files and SSH deployment as the organization scales past a handful
  of hosts.
sources:
  - title: Software Engineering at Google
    resource: "Software Engineering at Google (Winters, Manshreck, Wright), ch. 27"
---

# Central Compute Scheduler

Running jobs by SFTP-and-SSH works on one machine; at fifty or hundreds of
hosts it becomes a logistical nightmare — no automatic migration on machine
death, ad hoc progress monitoring, and a hand-maintained "sign up" file to
throttle who may use which machines. Google's early **Global WorkQueue** was
one internal answer; the durable pattern is progressive automation ending in
a **central scheduler** (Borg, Kubernetes, cloud autoscaling groups) that
holds the full machine inventory and makes placement decisions for the whole
fleet.

Typical automation ladder before the scheduler takes over:

1. **Deployment automation** — shell scripts give way to parallel deploy tools.
2. **Monitoring automation** — liveness and throughput metrics exported to a
   dashboard.
3. **Self-healing on the node** — a local agent kills and restarts a process
   when heartbeats or progress stall (cloud equivalent: recreate the VM or
   container on failed health checks).
4. **Central scheduling** — the turning point: a service that picks unoccupied
   machines and deploys automatically, eliminating the sign-up file and
   resembling earlier time-sharing architectures at fleet scale.

Once centralized, the scheduler can scan machine logs for fleet-wide bad-health
signals (mass disk read errors), **avoid placing work on broken machines**,
attempt automated remediation (reboot, disk scan) before paging a human, and
— once a machine is known broken — **reallocate its work elsewhere** without
manual migration. That last step is what makes [partial
failure](partial-failure.md) routine rather than exceptional at hundreds or
thousands of nodes: the [control plane](control-plane-vs-data-plane.md) absorbs
machine death as an expected event, not an operator incident.

This layer is a [control plane](control-plane-vs-data-plane.md) with the usual
blast-radius trade-offs: one bad scheduling decision or rollout script can
touch every node at once, so gradual rollout and an emergency manual path
still matter. It pairs with [ephemeral compute
instances](ephemeral-compute-instances.md) on the data plane — workers must
tolerate unilateral kill-and-relocate — and with accurate **declared resource
requirements** (CPU, RAM, disk) the scheduler uses to
[bin-pack](shared-host-multitenancy.md) many programs onto shared hosts.
When engineers' declared sizing drifts from a program's real usage, the
scheduler's placement assumptions break and [shared-host
isolation](shared-host-multitenancy.md) fails — a common path from gradual
config drift to outage.

For batch workloads, central scheduling enables [dynamic work
assignment](dynamic-work-assignment.md) over a shared queue instead of static
per-machine ownership. For serving workloads it maintains [service
discovery](service-discovery.md) indirection so callers never bind to hostnames
the scheduler may move. The scheduler itself is often backed by a small
[coordination service](coordination-services.md) cluster (Borgmaster backed by
Chubby is the canonical Google shape) so placement state stays consistent
across scheduler failover.
