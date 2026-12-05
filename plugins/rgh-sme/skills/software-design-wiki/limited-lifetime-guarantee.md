---
type: concept
title: "Limited Lifetime Guarantee: a Fixed Expiry Stated at Publication"
description: >
  A limited lifetime guarantee labels each published interface version with
  an expiration date fixed at release time, letting consumers plan migration
  from day one while binding the producer to backward-compatible-only change
  for the whole window.
sources:
  - title: "Patterns for API Design"
    resource: "Patterns for API Design (Zimmermann et al.), ch. 8"
---

Unlike [aggressive obsolescence](aggressive-obsolescence.md), where the
removal date is set only when something is declared obsolete, here the
expiry is published alongside the version itself — no further coordination
is needed, because both sides know the deadline from day one. Practical
windows run in multiples of months (6, 12, 18, 24). The expiry itself
functions as an implicit deprecation notice and decommission date.

The guarantee buys consumers plannability at three producer costs. First,
the producer cannot respond to urgent breaking-change needs during the
window. Second, it must constrain evolution to backward-compatible changes
for the window's duration, accumulating workaround debt (awkward names,
dual-purpose fields) and growing regression-testing burden. Third, it may
block adoption of new technology on the producer side, indirectly hurting
consumers too. Consumers pay as well: they must upgrade on a fixed date
that may collide with their own roadmap — a real problem for software that
is no longer actively maintained — so this policy still forces change, it
merely makes the change predictable.

Compared with [two versions in
production](two-versions-in-production.md), which ties removal to the
*next* release and is therefore harder for consumers to plan around in
isolation, the fixed date is the whole point: choose the lifetime
guarantee when consumers need a firm planning horizon, and combine the two
policies when both a bounded version count and a firm date are wanted.
