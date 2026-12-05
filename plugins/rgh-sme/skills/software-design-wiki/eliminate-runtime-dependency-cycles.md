---
type: concept
title: Eliminate Runtime Dependency Cycles
description: >
  Break callback cycles by returning values so components can be understood and
  tested from a clear starting point.
sources:
  - title: "Unit Testing Principles, Practices, and Patterns"
    resource: "Khorikov, ch. 8"
---

Two components that call back into one another form a runtime cycle even if an
interface removes the compile-time cycle. The graph still lacks a clear entry
point, must be understood as a cluster, and is difficult to split for tests.

Prefer a one-way call that returns a result to the original component. The
caller can then decide what happens next without passing itself as a callback.
Where a cycle cannot be removed, keep the interdependent cluster as small as
possible.
