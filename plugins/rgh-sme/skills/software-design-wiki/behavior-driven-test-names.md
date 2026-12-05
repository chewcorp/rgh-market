---
type: concept
title: Behavior-Driven Test Names
description: >
  Name a test for its starting state, action, and expected outcome so a failure
  report communicates the broken guarantee.
sources:
  - title: "Software Engineering at Google"
    resource: "Winters, Manshreck, and Wright, ch. 14"
---

Names such as `testUpdateBalance` identify a production method but not the
behavior expected from it. Prefer a sentence-like guarantee such as
`shouldRejectWithdrawalWhenBalanceIsEmpty`, including the starting state when
it changes the outcome.

The name is often the only test information visible in a failure report, so
verbosity is useful here. An `and` joining two outcomes usually signals that the
test should split into two [units of behavior](unit-of-behavior-testing.md).
