---
type: concept
title: London Unit-Test Isolation
description: >
  London-style unit tests isolate one class from mutable collaborators by
  replacing those collaborators with test doubles.
sources:
  - title: "Unit Testing Principles, Practices, and Patterns"
    resource: "Khorikov, ch. 2"
---

Under the London school, the system under test is usually one class and every
mutable collaborator is replaced by a test double. This can simplify a large
object graph and make a failure point directly at the isolated class, while
also supporting outside-in TDD before collaborators exist.

The tradeoff is pressure toward interaction assertions and interfaces created
solely for mocking. Ubiquitous isolation can hide a poorly factored dependency
graph and couple tests to call mechanics; use
[classical isolation](classical-unit-test-isolation.md) when real private
collaborators are cheap and deterministic.
