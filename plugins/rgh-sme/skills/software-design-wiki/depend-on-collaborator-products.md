---
type: concept
title: Depend on Collaborator Products
description: >
  Pass the value produced by an external collaborator into decision code rather
  than passing the collaborator itself.
sources:
  - title: "Unit Testing Principles, Practices, and Patterns"
    resource: "Khorikov, ch. 6"
---

A database, clock, or filesystem is mutable or proxies data not yet in memory;
passing it into domain logic introduces hidden inputs and prevents output-based
testing. Query it at the boundary and pass the resulting immutable value into
the decision instead.

This preserves a [functional core](functional-core-mutable-shell.md). When a
later decision determines whether the query is needed, choose explicitly
between unconditional prefetch cost and a staged eligibility check such as
[Can-Execute/Execute](can-execute-execute-pattern.md).
