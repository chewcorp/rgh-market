---
type: concept
title: Single-Operation Client Goal
description: >
  Requiring several public calls for one client goal often reveals leaked
  sequencing or invariant-preservation responsibilities.
sources:
  - title: "Unit Testing Principles, Practices, and Patterns"
    resource: "Khorikov, ch. 5"
---

As a heuristic, one client goal should usually be achievable through one public
operation. If a caller must normalize, set, validate, and commit separately,
the object has exported coordination that belongs behind its boundary. Move
that sequence inside the operation so the object can enforce its own invariants.

The heuristic is strongest for business behavior and not universal for every
low-level protocol. Use it to inspect
[public API alignment](public-api-observable-behavior-alignment.md), not as a
mechanical ban on multi-step interfaces.
