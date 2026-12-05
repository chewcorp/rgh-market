---
type: concept
title: Container Image Freshness Gating
description: >
  Patch by rebuilding immutable container images in the registry and rolling
  them out like code, refusing to deploy images older than a freshness bound
  so stale unpatched builds can never return to production.
sources:
  - title: "Building Secure and Reliable Systems"
    resource: "Building Secure and Reliable Systems (Adkins, Beyer, Blankinship, Lewandowski, Oprea, Stubblefield), ch. 7"
---

# Container Image Freshness Gating

Because containers are immutable — never patched live, only rebuilt and
redeployed — a security patch to a containerized workload is not a
special operation: patch the image in the registry and roll it out as
one unit through the same pipeline as a code change, complete with
monitoring and [canary release](canary-release.md) stages. Immutable
images also give content addressability: the registry records exactly
which builds are deployed, so a newly disclosed vulnerability can be
answered by identifying susceptible image versions rather than scanning
production clusters.

The failure mode this needs a gate against is staleness in both
directions. Old containers running in production accumulate unpatched
vulnerabilities, so monitor container age and redeploy regularly enough
that long-lived containers don't exist. And a rollback or stale deploy
can reintroduce an unpatched image, so enforce that only recently built
containers may deploy to production — a build-timestamp bound on what
the pipeline will promote, applied the same way [build-once-promote-artifact](build-once-promote-artifact.md)
pins *which* artifact promotes.

The same rebuild discipline is what makes an [expedited security patch
rollout](expedited-security-patch-rollout.md) feasible for container
fleets: if every deploy is already a fresh-image rollout, the emergency
path reuses the ordinary path at higher speed instead of requiring a
separate patching procedure.
