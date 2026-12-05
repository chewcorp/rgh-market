---
type: concept
title: Server Image Pipeline
description: >
  A pipeline that rebuilds versioned server (VM) images on a schedule or on
  input change, testing each candidate from a fresh instance before marking
  it ready for use.
sources:
  - title: Infrastructure as Code
    resource: "Infrastructure as Code (Kief Morris), ch. 13"
---

# Server Image Pipeline

Custom server images go stale as OS patches, base-image updates, and
configuration changes accumulate — and patching long-lived servers in place
reintroduces the [environment drift](environment-drift.md) that
[immutable infrastructure](immutable-infrastructure.md) exists to prevent.
The pipeline answer is to rebuild images the way application pipelines
rebuild binaries: a dedicated pipeline with build, test, and delivery
stages that produces a versioned image as its promotable artifact, distinct
from the per-commit [container image](container-image-as-pipeline-artifact.md)
pipeline by running on a schedule (e.g. weekly) as well as on input change.

## Build stage

The build stage assembles a release-candidate image from code: builder
definition, origin image, server-configuration code, and packages. Trigger
it on changes to the builder code or origin image, plus a scheduled run
that rolls up the smaller input changes (package updates) that are hard to
detect individually. Tag the output with a version — semantic versioning
plus a build timestamp, in the image name or tags — and mark it as an
untested candidate, not yet ready for use.

## Test the final image, not the builder instance

Test by booting a fresh instance *from the finished image* and running the
standard server-code checks against it — never only against the builder
instance before it is converted, since conversion can change the server
(test residue can also pollute the image under test). Only a candidate
whose fresh instance passes gets tagged ready for downstream use.

## Deliver by version, tracked per instance

Downstream pipelines consume images by pinned version, testing
compatibility before rolling forward — never by floating "latest". Keep a
live mapping of running instances to the image version that created them
(or an age policy, e.g. rebuild anything older than three months) so a
vulnerability fix in a new image version translates directly into a list
of instances to rebuild. Prefer baking each new version fresh from origin
over reheating the previous image: reheating carries forward leftovers
(e.g. a package you meant to remove) that fresh builds simply omit.

## Keep the layering shallow

Layered images (a base OS image feeding role images feeding app images)
multiply pipeline latency: each layer's pipeline must complete before the
next triggers, so a base change can take several pipeline-runs to reach
the bottom of the stack. Where the hierarchy gets deep, apply the layered
configuration code directly to each image from scratch instead — same
layered model, but every image's pipeline reacts to a base-code change
immediately rather than waiting its turn in the chain.
