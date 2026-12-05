---
type: concept
title: Filtering Repeated Fields
description: >
  Filter repeated fields by membership rather than array position unless order
  is an explicit part of the resource contract.
sources:
  - title: "API Design Patterns"
    resource: "Geewax, ch. 22"
---

An expression such as `tags[0] = "new"` turns incidental serialization order
into contract semantics and silently changes results after reordering. Treat
repeated values as unordered and support predicates such as membership or
presence.

When position genuinely matters, model it as explicit data on each item rather
than deriving meaning from an array index. This keeps filtering stable across
representation changes.
