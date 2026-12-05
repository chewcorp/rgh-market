---
type: concept
title: Trivial Code Test Omission
description: >
  Code with little domain significance, branching, or hidden behavior often
  costs more to test than the regression protection it provides.
sources:
  - title: "Unit Testing Principles, Practices, and Patterns"
    resource: "Khorikov, ch. 7"
---

Parameterless constructors, direct properties, and similarly trivial code can
have negligible regression surface. Tests for them repeat the implementation,
increase suite maintenance, and create coverage without meaningful confidence.
Omit these tests when the code has neither domain significance nor effective
complexity.

Visible branch count is only a starting signal. Casts, indexing, framework
conversion, and reconstruction may contain hidden failure decisions and merit
tests even when cyclomatic complexity looks low. Apply
[risk-driven test selection](risk-driven-test-selection.md), not a coverage
quota.
