---
type: concept
title: Test Net Value
description: >
  Keep a test only when its regression protection and feedback exceed its
  ongoing execution, comprehension, false-alarm, and refactoring costs.
sources:
  - title: "Unit Testing Principles, Practices, and Patterns"
    resource: "Khorikov, ch. 1"
---

Test code is a liability as well as a safety asset. Every test must be run,
read, debugged when it fails, and updated when legitimate design changes occur.
A brittle or low-risk test can have zero or negative net value even though it
raises coverage.

Favor tests around important domain behavior and remove or refactor tests whose
maintenance dominates their protection. This cost-benefit judgment is the unit
of [sustainable test growth](unit-testing-for-sustainable-growth.md), not a
blanket instruction to maximize test count.
