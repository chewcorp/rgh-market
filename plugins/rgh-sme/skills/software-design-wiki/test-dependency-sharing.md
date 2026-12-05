---
type: concept
title: Test Dependency Sharing
description: >
  A dependency is shared when it gives tests a channel through which they can
  affect one another's outcomes.
sources:
  - title: "Unit Testing Principles, Practices, and Patterns"
    resource: "Khorikov, ch. 2"
---

Classify a dependency by test ownership, not by its production lifetime. A
static mutable field, database, or filesystem is shared when tests reuse and
mutate it; a production singleton can be private to a test if the harness can
construct a fresh instance. Conversely, an out-of-process read-only service may
be slow or unstable without being shared because tests cannot change it.

Eliminate sharing with a fresh fixture, an isolated resource instance, or a
[test double](mock-objects.md). This is the mechanism behind
[classical unit-test isolation](classical-unit-test-isolation.md).
