---
type: concept
title: Expedited Security Patch Rollout
description: >
  Roll out an emergency security patch through the same gradual stages as
  any release but on a compressed timeline, accelerating the push mechanism
  instead of skipping validation.
sources:
  - title: "Building Secure and Reliable Systems"
    resource: "Building Secure and Reliable Systems (Adkins, Beyer, Blankinship, Lewandowski, Oprea, Stubblefield), ch. 7"
---

# Expedited Security Patch Rollout

A zero-day vulnerability inverts the normal speed-safety tradeoff: every
hour unpatched is active exposure, but a rushed patch that breaks systems
is not better for reliability than the vulnerability. The resolution is
to compress the timeline without deleting the stages — run the normal
[staged percentage rollout](staged-percentage-rollout.md) (test, canary,
gradual production) on the order of hours or days instead of weeks.

Three properties make this possible, all built ahead of time:

- **An acceleratable push mechanism.** The ordinary release pipeline must
  have a faster gear: shorter-than-usual validation before full rollout
  to affected systems. This is built and exercised before the emergency,
  not improvised during it — distinct from an [emergency change
  breakglass](emergency-change-breakglass.md), which bypasses gates; here
  the gates still run, just faster.
- **Risk-tiered speed.** Not every fleet needs the same pace. Low-risk
  standardized systems patch fast once they pass the compressed
  validation; nonstandard or inherited systems get manual intervention
  and targeted notifications. Standardizing software distribution ahead
  of time is what keeps the slow tier small.
- **Rollout progress monitoring.** Track which systems are patched, which
  remain vulnerable, and whether the vulnerability is being actively
  exploited — that telemetry decides whether to speed up or slow down
  mid-rollout.

Two further disciplines: apply the critical patch *independently* rather
than accelerating every in-flight rollout alongside it, and where no
patch exists yet, mitigate first (restrict access to the vulnerable
component) rather than waiting unprotected. Slowing down remains an
option too — if the patch shows a higher-than-expected error rate,
[roll back, debug, and roll out again](rollback-vs-roll-forward.md)
rather than pushing through.
