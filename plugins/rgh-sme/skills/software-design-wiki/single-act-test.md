---
type: concept
title: Single-Act Test
description: >
  A test should normally contain one act phase so it verifies one cohesive
  behavior and localizes failures.
sources:
  - title: "Unit Testing Principles, Practices, and Patterns"
    resource: "Khorikov, ch. 8"
---

Chaining arrange-act-assert sequences often uses one tested behavior as setup
for another, but it couples their failures and obscures which guarantee the
test names. Split each act into its own test even when that duplicates setup.

The narrow exception is an end-to-end scenario whose external dependency is
slow, rate-limited, or unusually difficult to reach in the needed state. A unit
test has no such justification and should always test one
[unit of behavior](unit-of-behavior-testing.md).
