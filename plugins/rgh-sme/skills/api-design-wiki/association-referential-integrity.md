---
type: concept
title: Association Referential Integrity
description: >
  On participant deletion, either restrict deletion or leave association
  references dangling instead of triggering unbounded cascades.
sources:
  - title: "API Design Patterns"
    resource: "Geewax, ch. 14"
---

Deleting or nulling every association can create a stampede of writes, while
cascading deletions can avalanche through a connected graph. A restrict policy
returns failed precondition until associations are removed; a do-nothing policy
keeps deletion bounded and makes consumers tolerate dangling membership.

Choose one policy explicitly and align it with the API's general
[dangling-reference contract](dangling-cross-reference.md).
