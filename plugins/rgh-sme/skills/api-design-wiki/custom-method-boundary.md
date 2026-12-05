---
type: concept
title: Custom Method Boundary
description: >
  Use a custom method when an operation cannot preserve the semantic guarantees
  of a standard resource method.
sources:
  - title: "API Design Patterns"
    resource: "JJ Geewax, ch. 9"
---

Standard methods should retain their predictable meaning. An operation that
causes external side effects, coordinates several systems, or represents a
state transition rather than a field assignment deserves an explicitly named
custom method. For example, creating an email draft and sending it are separate
operations even if sending also changes the stored state.

A custom method is not a substitute for sound resource modelling. Before
adding one, test whether the operation is ordinary creation, retrieval, update,
or deletion obscured by a poor resource boundary.
