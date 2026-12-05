---
type: concept
title: Prefer Real Test Dependencies
description: >
  Use a real dependency in tests when it is fast, deterministic, and simple to
  construct because realism maximizes fidelity to production behavior.
sources:
  - title: "Software Engineering at Google"
    resource: "Winters, Manshreck, and Wright, ch. 13"
---

Isolation arbitrarily limits a test to the behavior encoded in its doubles. A
real in-process dependency exercises its actual contract, and a defect in that
dependency correctly fails callers that would be at risk in production.

Replace the dependency only when measured execution time, nondeterminism, or
construction complexity makes realism impractical. Reuse production factories
or dependency-injection wiring to avoid brittle hand-built object graphs, and
prefer a high-fidelity [fake](fake-objects.md) before inline stubbing or
interaction-heavy mocks.
