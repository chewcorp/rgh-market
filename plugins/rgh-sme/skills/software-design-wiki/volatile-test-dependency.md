---
type: concept
title: Volatile Test Dependency
description: >
  A volatile dependency requires non-default environment setup or produces
  nondeterministic behavior, independently of whether tests share it.
sources:
  - title: "Unit Testing Principles, Practices, and Patterns"
    resource: "Khorikov, ch. 2"
---

Volatility and sharing are different test-design properties. Databases and
remote APIs need environment setup; clocks and random generators are
nondeterministic. Any may be private to one test yet still make the test slow,
fragile, or irreproducible.

Inject deterministic substitutes or virtualize the resource when volatility
prevents a fast local test. Use [test dependency sharing](test-dependency-sharing.md)
separately to decide whether tests can interfere with one another.
