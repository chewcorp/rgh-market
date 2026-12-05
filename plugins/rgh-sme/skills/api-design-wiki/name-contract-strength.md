---
type: concept
title: Name Contract Strength
description: >
  A field name must not imply a stronger guarantee than the server actually
  provides.
sources:
  - title: "API Design Patterns"
    resource: "Geewax, ch. 3"
---

`pageSize` sounds like an exact requested count; `maxPageSize` states that the
server may return fewer while more results still exist. Similar distinctions
between target, limit, estimate, and observed value prevent clients from
building incorrect termination or capacity assumptions.

Choose names from the contract semantics, not the internal variable that first
implemented them.
