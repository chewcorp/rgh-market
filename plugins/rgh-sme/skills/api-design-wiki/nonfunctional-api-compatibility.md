---
type: concept
title: Nonfunctional API Compatibility
description: >
  Large latency, consistency, ordering, or model-output changes can be breaking
  even when the wire schema is unchanged.
sources:
  - title: "API Design Patterns"
    resource: "Geewax, ch. 24"
---

A tenfold latency increase may force asynchronous client design; delayed
visibility may break immediate-read assumptions; a new ML model can invalidate
reproducible results. These changes alter reasonable client behavior despite an
identical request and response shape.

Define tolerated service and semantic variation in the contract. When clients
need stable results or timing classes, make the new behavior opt-in or assign it
a new version.
