---
type: concept
title: Pure Function Contract
description: >
  A pure function exposes every input and output in its signature and returns
  the same result for the same inputs.
sources:
  - title: "Unit Testing Principles, Practices, and Patterns"
    resource: "Khorikov, ch. 6"
---

Mutation, exceptions, clock reads, database queries, and private mutable state
are hidden outputs or inputs when they do not appear in the function contract.
A practical test for purity is referential transparency: replacing the call
with its returned value must leave program behavior unchanged.

Pure functions support output-based tests with plain values and no doubles.
They are the decision units of a
[functional core](functional-core-mutable-shell.md), not a claim that useful
software can eliminate side effects altogether.
