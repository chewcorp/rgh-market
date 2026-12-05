---
type: concept
title: Infrastructure as Code
description: >
  Infrastructure defined in version-controlled files that automation provisions
  from makes environments reproducible instead of hand-configured.
sources:
  - title: "Continuous Delivery: Reliable Software Releases through Build, Test, and Deployment Automation"
    resource: "Continuous Delivery (Humble, Farley), ch. 11"
---

# Infrastructure as Code

Manual server configuration does not survive scale: every hand-tuned host
accumulates unique state, and rebuilding an environment means repeating
unrecorded steps from memory. Infrastructure as Code replaces that with
version-controlled definition files and automated scripts that provision
servers, networks, operating systems, and storage — so creating an
environment is running automation, not following a runbook by hand.

The definitions stack in layers — hardware or cloud capacity at the bottom,
then base OS, then middleware and runtimes, then the application itself —
and each layer is produced by automation rather than interactive setup:
unattended OS installation (PXE boot, Kickstart, Preseed, Cloud-init) for
the bottom, declarative configuration tools for the middle, versioned
application artifacts on top. Cloud APIs extend the same idea to capacity
itself: compute, storage, and networking are requested, scaled, and torn
down programmatically from inside deployment pipelines instead of ticketed
by hand.

This is the substrate the rest of automation stands on. Reproducible
provisioning is what makes [uniformity an automation
prerequisite](uniformity-as-automation-prerequisite.md) achievable rather
than aspirational — interchangeable instances automation can replace
without special-casing — and version-controlled definitions are what let
configuration automation [converge on a declared
state](convergent-vs-direct-orchestration.md) instead of depending on
whoever configured the machine last. Moving manual provisioning onto
versioned definitions is one of the climbs up the [automation maturity
spectrum](automation-maturity-spectrum.md), from documented procedure
toward self-service provisioning.
