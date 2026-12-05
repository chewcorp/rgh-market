---
type: concept
title: Domain-Significant Precondition Tests
description: >
  Test preconditions that express business invariants while omitting guards
  that merely protect incidental data shapes.
sources:
  - title: "Unit Testing Principles, Practices, and Patterns"
    resource: "Khorikov, ch. 7"
---

A precondition deserves a focused unit test when violating it would break a
domain rule, such as allowing a quantity that cannot validly be negative. The
test protects business meaning and documents an invariant clients must respect.

A guard for an internal array length, cast, or reconstruction shape may lack
that significance. Test it only when its failure risk justifies the maintenance
cost; otherwise prefer [trivial code omission](trivial-code-test-omission.md).
