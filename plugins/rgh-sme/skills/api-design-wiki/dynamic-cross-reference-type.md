---
type: concept
title: Dynamic Cross-Reference Type
description: >
  Pair an identifier with an explicit resource-type field when one reference
  slot can target several resource kinds.
sources:
  - title: "API Design Patterns"
    resource: "Geewax, ch. 13"
---

For a change-log target or other heterogeneous relationship, use fields such as
`targetId` and `targetType`. The type value should be stable, namespaced, and
documented so clients can select the correct resolver and validation rules.

Prefer a statically named [cross-reference](cross-reference-field.md) when the
target type is fixed; the dynamic pair costs more validation and client
dispatch complexity.
