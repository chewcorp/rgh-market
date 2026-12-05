---
type: concept
title: "Two Versions in Production: a Bounded Sliding Window of Supported Versions"
description: >
  Two-versions-in-production supports a fixed small number of incompatible
  interface versions concurrently and retires the oldest each time a new one
  ships, decoupling producer and consumer release cadences at a bounded
  maintenance cost.
sources:
  - title: "Patterns for API Design"
    resource: "Patterns for API Design (Zimmermann et al.), ch. 8"
---

Instead of forcing a simultaneous upgrade or supporting every historical
version forever, the producer keeps a fixed number of versions — usually
two — running in parallel and communicates that number as policy. Shipping
a new version retires the oldest still-running one, with migration guidance
and redirection for stragglers; consumers pick their own migration timing
inside the resulting sliding window and can observe required changes
without risking their primary production system. An [experimental
preview](experimental-preview.md) can serve as one of the supported
versions while it matures.

This balances both sides' effort: the producer supports a bounded, not
unlimited, number of versions, and gains freedom to make bolder changes in
a new version since existing consumers stay on the prior one until they
choose to move; consumers get a real migration window but no eternal
guarantee, so they must budget for periodic upgrades over the interface's
lifetime. A side benefit is rollback: if a redesign proves flawed, the
prior version is still live to fall back to. Fully compatible patch-level
updates (per [semantic versioning](semantic-versioning-contract.md)) can
replace an active version in place without violating the "two" constraint —
the count applies to incompatible major versions.

Two costs to weigh. First, removal timing is *dynamic* — tied to the next
release rather than a calendar date — so consumers cannot plan in isolation
the way a [limited lifetime guarantee](limited-lifetime-guarantee.md)
allows; combine the two when a firm expiration date is also needed. Second,
an N-in-production variant (three or more concurrent versions) buys
consumers more migration time at proportionally higher producer
maintenance and operations cost, so N should stay small. This is the
rolling-update counterpart to one-shot
[deprecation](interface-evolution-deprecation-versioning-extension.md):
same goal of changing a published contract without breaking every
dependent, with the cost made explicit as concurrently maintained versions.
