---
type: concept
title: Public API and Observable Behavior Alignment
description: >
  A well-designed API exposes all client-relevant behavior while keeping every
  implementation detail private.
sources:
  - title: "Unit Testing Principles, Practices, and Patterns"
    resource: "Khorikov, ch. 5"
---

Align the mechanical public/private boundary with the semantic boundary defined
by [client goals](client-goal-defines-observable-behavior.md). Public operations
and state should serve a client goal; helpers, normalization steps, collaborator
collections, and other mechanics should remain private.

This alignment improves both encapsulation and test design. Clients cannot
bypass invariants by coordinating internal steps, and tests have no accessible
surface except behavior that matters. A public helper that exists only so a
client can preserve the object's invariant is evidence that responsibility has
leaked through the interface.
