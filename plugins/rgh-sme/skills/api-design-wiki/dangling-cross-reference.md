---
type: concept
title: Dangling Cross-Reference
description: >
  Ordinary cross-references may remain after their target is deleted, and
  clients should treat target existence as a separate check.
sources:
  - title: "API Design Patterns"
    resource: "Geewax, ch. 13"
---

Blocking target deletion can deadlock circular references and force consumers
to remove thousands of dependents. Clearing every reference adds unbounded
fan-out and side effects to deletion. Leaving the identifier intact gives delete
a bounded, consistent contract.

Document that dereference may return not found and make clients handle it. Use
[hierarchical ownership](resource-hierarchy-semantics.md), not ordinary
cross-reference, when parent deletion is intended to cascade.
