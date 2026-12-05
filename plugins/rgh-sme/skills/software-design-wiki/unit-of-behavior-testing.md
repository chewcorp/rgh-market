---
type: concept
title: Unit of Behavior Testing
description: >
  A unit test should verify one cohesive, client-meaningful behavior rather
  than mechanically correspond to one production class or method.
sources:
  - title: "Unit Testing Principles, Practices, and Patterns"
    resource: "Khorikov, ch. 2"
---

Define a test's unit by the behavior it tells a client-facing story about. The
behavior may require several collaborating classes; the number of code units is
irrelevant when the test remains fast and independent. Splitting below a
cohesive behavior often yields implementation-level tests that are harder to
understand and easier to break during refactoring.

This framing follows [client goals](client-goal-defines-observable-behavior.md)
and challenges one-test-class-per-production-class conventions. If exercising
one behavior pulls in an enormous object graph, treat that difficulty as
[testability](testability.md) feedback rather than automatically mocking every
edge.
