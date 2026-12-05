---
type: concept
title: Polymorphic Type Discriminator
description: >
  Give a polymorphic resource an explicit string discriminator and normally
  keep its subtype immutable after creation.
sources:
  - title: "API Design Patterns"
    resource: "Geewax, ch. 16"
---

A validated string `type` field identifies which subtype rules and payload
shape apply. A string can evolve more flexibly than a closed generated enum and
supports ordinary [filtering](server-side-list-filtering.md).

Changing subtype can invalidate relationships and assumptions held by clients
or other resources. Treat the discriminator as create-time data unless the
domain has explicit, safe transition semantics.
