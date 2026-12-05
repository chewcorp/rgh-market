---
type: concept
title: Advisory Page Size
description: >
  Treat the requested page size as an upper bound so the server can preserve
  latency under uneven or expensive scans.
sources:
  - title: "API Design Patterns"
    resource: "JJ Geewax, ch. 21"
---

A server may return fewer than `maxPageSize` results when filling the page would
exceed its work or latency budget. This permits progress through sparse or
unindexed results without turning every scan into an unbounded request.

Publish a consistent default across the API, reject negative values, and
either cap or reject excessive values. Consumers must use the continuation
token—not page fullness—to decide whether traversal is complete.
