---
type: concept
title: "Versioning Policy Trade-Offs: Granularity, Stability, and User Buckets"
description: >
  Compatibility and versioning choices trade off along fixed spectrums —
  granularity versus simplicity, stability versus new functionality — and
  should be judged by the resulting distribution of consumers across
  cannot-use, mad, okay, and happy buckets rather than by maximizing any
  single bucket.
sources:
  - title: "API Design Patterns"
    resource: "API Design Patterns (Geewax), ch. 24"
---

Three spectrums, each with no universally right point — but improvising
per release frustrates consumers more than committing to a deliberate
position:

- **Granularity vs. simplicity.** Treat every change as incompatible and
  consumers can pin precisely, but versions multiply and pinning a version
  means accepting *all* changes up to that point — an old behavior plus a
  recent feature cannot be combined without taking everything in between.
  Treat every change as compatible and there is a single version forever:
  maximally simple, but oversimplified for consumers with real stability
  needs. The workable middle is a compatibility policy tuned to a
  reasonable version count plus a deprecation policy that retires old
  versions over time.
- **Stability vs. new functionality.** Perfect stability means never
  changing anything — not even security patches or dependency upgrades, any
  of which some consumer could notice. Ship-everything-immediately makes
  the compatibility policy load-bearing. Different populations skew
  differently (large institutions toward stability, startups toward
  features); the failure mode is having no deliberate position.
- **Happiness vs. ubiquity.** Model consumers in four buckets: cannot use,
  mad, okay, happy. Maximizing "happy" without regard for the rest pushes
  many consumers into "cannot use"; minimizing "cannot use" pushes many
  into "mad." The practical goal is a balanced distribution — "cannot use"
  kept low with a respectable share "happy" — accepting that no single
  policy makes everyone happy.

These spectrums are the decision frame for picking a concrete [release
strategy](version-release-strategy.md): perpetual stability bets on
ubiquity, a sliding window bets on happiness-through-freshness, and
[semantic versioning](semantic-versioning-contract.md) is the labeling
layer that makes whichever bet was placed legible to consumers.
