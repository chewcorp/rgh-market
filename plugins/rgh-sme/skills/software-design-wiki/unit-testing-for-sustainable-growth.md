---
type: concept
title: Unit Testing for Sustainable Growth
description: >
  Unit tests sustain development speed by detecting regressions while code is
  continually cleaned and changed.
sources:
  - title: "Unit Testing Principles, Practices, and Patterns"
    resource: "Khorikov, ch. 1"
---

The goal of unit testing is not the number of tests or bugs found today; it is
to keep a project safe to evolve. Without a regression safety net, each change
adds uncertainty and encourages tactical edits, allowing complexity to
accumulate until delivery slows.

Tests pay their long-term cost only when they support
[safe refactoring](unit-tests-enable-safe-refactoring.md) and preserve behavior
across future changes. Evaluate each test by that contribution rather than by
its existence.
