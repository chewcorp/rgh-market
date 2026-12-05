---
type: concept
title: Microservice Hotswap Isolation Testing
description: >
  Post-submit failure isolation that runs one microservice at head against
  production versions of the rest, using request-level backend swapping to
  avoid O(N²) environment fan-out.
sources:
  - title: "Software Engineering at Google"
    resource: "Software Engineering at Google (Winters, Manshreck, Wright), ch. 25"
---

# Microservice Hotswap Isolation Testing

When a distributed stack can't afford a fully [hermetic
testing](hermetic-testing.md) presubmit suite, post-submit isolation still
needs to answer: did *this* service's change break the system, or did an
upstream dependency?

Naive approach: for each of N microservices, run an environment with that
service at head and the other N−1 at production (or near-production)
versions. That is O(N²) to provision and maintain.

**Hotswapping** reduces cost to O(N): run only N servers — one per
microservice cut at head — and reuse the same production backends. A
request instructs a server to swap in a different backend address than
usual, simulating "this microservice at head, everything else prod" without
building N separate stacks.

This complements [CI culprit finding](ci-culprit-finding.md) for
microservice architectures where [version skew during
rollout](version-skew-during-rollout.md) makes staged upstream/downstream
combinations prone to false positives. Hotswap targets post-submit signal
when full hermetic presubmit is infeasible for decentralized stacks.

Pair with [known failure suppression in CI](known-failure-suppression-in-ci.md)
when post-submit large tests remain flaky or expensive to debug — blocking
all development on them is usually worse than tracking failures in a
curated hotlist.
