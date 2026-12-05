---
type: concept
title: Stability vs. API Evolution
description: >
  An API versioning policy must deliberately balance long-lived client stability
  against delivery of features, fixes, and mandatory platform changes.
sources:
  - title: "API Design Patterns"
    resource: "Geewax, ch. 24"
---

Perfect immobility prevents security, legal, dependency, and functionality
changes; maximal delivery speed makes every client absorb continuous behavior
change. Neither extreme serves a heterogeneous user base.

Choose and publish a position based on migration capacity, device lifetime,
regulatory needs, and product pace. Consistency of the policy is itself part of
developer experience, even when no point satisfies every client.
