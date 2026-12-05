---
type: concept
title: Behavioral API Description
description: >
  Document preconditions, postconditions, invariants, state changes, idempotency,
  consistency, freshness, and invocation sequences alongside wire syntax.
sources:
  - title: "Patterns for API Design"
    resource: "Zimmermann et al., ch. 9"
---

A schema can validate shape while leaving clients unable to predict what a call
does, when it may be repeated, or when a write becomes visible. Capture these
dynamic semantics in domain language that subject-matter experts understand and
with enough technical precision to build reliable clients.

Keep implementation details such as downstream topology private unless they are
part of the observable service contract.
