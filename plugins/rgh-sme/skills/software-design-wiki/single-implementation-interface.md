---
type: concept
title: Single-Implementation Interface
description: >
  An interface with one implementation is a test seam or speculation, not
  evidence of a discovered abstraction.
sources:
  - title: "Unit Testing Principles, Practices, and Patterns"
    resource: "Khorikov, ch. 8"
---

An abstraction is demonstrated by multiple substitutable implementations with
a shared contract. Creating `IFoo` beside the only `Foo` does not reduce runtime
coupling by itself and often adds navigation cost in anticipation of a future
that may never arrive.

Use a single-implementation interface deliberately when an unmanaged external
dependency needs an interaction-testing seam. Do not add one around in-process
domain classes merely to mock their interactions; that violates
[YAGNI](yagni.md) and encourages implementation-coupled tests.
