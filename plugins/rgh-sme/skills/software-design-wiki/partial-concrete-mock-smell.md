---
type: concept
title: Partial Concrete Mock Smell
description: >
  Mocking selected methods of a concrete class often reveals that I/O and
  domain calculation responsibilities should be split.
sources:
  - title: "Unit Testing Principles, Practices, and Patterns"
    resource: "Khorikov, ch. 11"
---

A partial mock preserves some concrete behavior while overriding other methods.
The need commonly arises when one class both communicates with an external
dependency and performs a calculation: tests want the real calculation but
must suppress the I/O.

Extract an I/O gateway behind an interface and pass its returned values into a
plain calculation component. This restores
[complexity-collaborator separation](complexity-collaborator-separation.md) and
removes the need to mock the production class itself.
