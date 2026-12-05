---
type: concept
title: Flatten Resource Hierarchies
description: >
  Remove hierarchy levels whose deletion and access do not truly cascade,
  representing them as fields or ordinary references instead.
sources:
  - title: "API Design Patterns"
    resource: "Geewax, ch. 4"
---

Deep nested paths require excessive context to identify a resource and make
common cross-level listing awkward. For each level, ask whether the child
actually shares the parent's lifecycle and authorization scope. If not, demote
the level to a field or [cross-reference](purposeful-resource-relationships.md)
and use filtering for grouping.

Flattening does not require deleting the demoted resource type; it removes only
the false ownership relationship.
