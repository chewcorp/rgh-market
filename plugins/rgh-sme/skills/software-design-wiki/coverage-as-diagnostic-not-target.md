---
type: concept
title: Coverage as a Diagnostic, Not a Target
description: >
  Low coverage can reveal missing tests, but high coverage cannot prove that
  meaningful outcomes are asserted or that a suite is valuable.
sources:
  - title: "Unit Testing Principles, Practices, and Patterns"
    resource: "Khorikov, ch. 1"
---

Line and branch coverage measure execution, not verification. A test without
assertions can execute every line while protecting no behavior, and simple code
restructuring can change line coverage without changing test value. Hidden
paths inside libraries are also absent from the metric.

Use low coverage in important code as a prompt for investigation. Do not set a
mandatory percentage as the goal: it creates incentives for assertion-free or
trivial tests with poor [net value](test-net-value.md). Judge tests individually
by the outcomes they verify and their resistance to refactoring.
