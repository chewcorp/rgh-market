---
type: concept
title: Association Managing Side
description: >
  An add/remove relationship contract must choose one resource as the manager
  to keep mutation semantics and naming unambiguous.
sources:
  - title: "API Design Patterns"
    resource: "Geewax, ch. 15"
---

Decide whether users are added to groups or groups are added to users. The
managing resource appears as the parent and owns the custom methods; the other
resource is passed as an identifier. Choose the direction that matches domain
authority and the common mutation path, not arbitrary storage layout.

Both directions can still expose list views, but only one direction owns
relationship mutation.
