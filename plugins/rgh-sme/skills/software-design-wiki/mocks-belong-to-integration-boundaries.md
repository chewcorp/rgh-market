---
type: concept
title: Mocks Belong to Integration Boundaries
description: >
  Interaction mocks should appear in controller integration tests, not in unit
  tests of domain decisions.
sources:
  - title: "Unit Testing Principles, Practices, and Patterns"
    resource: "Khorikov, ch. 9"
---

If domain code follows [complexity-collaborator separation](complexity-collaborator-separation.md),
only controllers communicate with unmanaged out-of-process dependencies. Those
external commands may require mocks; domain behavior should be tested with
values and real in-process collaborators.

Mock count does not define test scope. One behavior may legitimately produce
commands to several unmanaged dependencies, while one mock of a domain class is
already a warning that internal interactions are being tested.
