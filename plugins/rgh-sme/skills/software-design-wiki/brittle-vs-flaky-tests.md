---
type: concept
title: Brittle vs. Flaky Tests
description: >
  A brittle test fails after a harmless code change, while a flaky test changes
  outcome without any code change.
sources:
  - title: "Software Engineering at Google"
    resource: "Winters, Manshreck, and Wright, ch. 14"
---

Both failures waste diagnosis time but indicate different design problems.
Brittleness points to an unintended coupling between a test and implementation
structure. Flakiness points to nondeterminism, shared state, timing, or an
uncontrolled environment.

For brittleness, apply the [test change response](test-change-response.md) and
move assertions to the [public test front door](public-api-test-front-door.md).
For flakiness, remove shared or [volatile test dependencies](volatile-test-dependency.md)
and make execution hermetic.
