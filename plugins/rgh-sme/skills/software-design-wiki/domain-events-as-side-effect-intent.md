---
type: concept
title: Domain Events as Side-Effect Intent
description: >
  Domain objects can emit immutable event values that describe external effects
  without directly invoking out-of-process collaborators.
sources:
  - title: "Unit Testing Principles, Practices, and Patterns"
    resource: "Khorikov, ch. 7"
---

When a business decision determines whether an external message should exist,
record that decision as an immutable, past-tense domain event. The application
service dispatches accumulated events only after the operation completes. This
keeps the rule near the domain state while leaving the message bus outside the
domain model.

Tests can assert on the emitted value rather than mock and verify bus calls.
This abstracts the application of a side effect under
[read-decide-act architecture](read-decide-act-architecture.md) and preserves
the difference between business-visible messages and incidental persistence
mechanics.
