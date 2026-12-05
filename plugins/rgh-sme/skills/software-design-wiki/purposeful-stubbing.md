---
type: concept
title: Purposeful Stubbing
description: >
  Stub a dependency only to force a state that is hard to produce realistically
  and make every stub directly relevant to the assertion.
sources:
  - title: "Software Engineering at Google"
    resource: "Winters, Manshreck, and Wright, ch. 13"
---

Inline hard-coded returns are appropriate for rare errors or states that a real
implementation or fake cannot trigger cheaply. Each stub should have an obvious
causal relationship to the behavior being asserted.

Many stubs indicate either an overcomplicated system under test or a test that
duplicates implementation details. Stubs cannot model realistic internal state
transitions such as save-then-read; prefer a real dependency or
[contract-faithful fake](fake-contract-fidelity.md) for those behaviors.
