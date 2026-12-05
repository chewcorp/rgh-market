---
type: concept
title: Test Maintainability Costs
description: >
  Test maintainability depends on both comprehension cost and the operational
  burden of running its dependencies.
sources:
  - title: "Unit Testing Principles, Practices, and Patterns"
    resource: "Khorikov, ch. 4"
---

Large, obscure tests cost time every time they fail or serve as documentation.
Tests that need databases, networks, or special environments also cost effort
to provision and keep reliable. These are separate maintenance dimensions even
when execution time itself is acceptable.

Use [complete and concise tests](complete-and-concise-tests.md) to reduce
comprehension cost and substitute shared or
[volatile dependencies](volatile-test-dependency.md) where their operational
burden exceeds the fidelity they provide. Include both costs in
[test net value](test-net-value.md).
