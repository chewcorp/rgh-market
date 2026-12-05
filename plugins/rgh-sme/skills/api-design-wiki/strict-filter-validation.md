---
type: concept
title: Strict Filter Validation
description: >
  Reject unknown fields, invalid positions, and type-mismatched comparisons
  instead of guessing or silently treating them as nonmatches.
sources:
  - title: "API Design Patterns"
    resource: "Geewax, ch. 22"
---

A typo that returns an empty collection looks like valid data and is difficult
to diagnose. The same filter syntax may later drive a purge or other destructive
operation, where lenient interpretation can be catastrophic. Validate names,
operators, types, and supported access paths before evaluation.

Return a specific contract error that identifies the invalid expression
location. Read-only usage is not a reason to weaken semantics shared across
operations.
