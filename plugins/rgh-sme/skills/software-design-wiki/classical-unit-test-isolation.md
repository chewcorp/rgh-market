---
type: concept
title: Classical Unit-Test Isolation
description: >
  Classical unit testing isolates tests from one another while allowing a test
  to exercise multiple cooperating production objects.
sources:
  - title: "Unit Testing Principles, Practices, and Patterns"
    resource: "Khorikov, ch. 2"
---

Under the classical school, isolation means that tests can run in any order or
in parallel without changing one another's outcomes. A unit may include several
classes as long as the test receives fresh private dependencies and does not
mutate state shared with other tests.

This style uses real in-process collaborators and replaces only dependencies
whose sharing, slowness, or environment needs prevent fast independent tests.
It therefore targets [units of behavior](unit-of-behavior-testing.md), not a
one-test-class-per-production-class structure.
