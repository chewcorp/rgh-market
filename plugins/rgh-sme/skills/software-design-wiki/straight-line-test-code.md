---
type: concept
title: Straight-Line Test Code
description: >
  Tests should use fixed inputs and literal expectations so their correctness
  is evident without mentally executing loops, branches, or calculations.
sources:
  - title: "Software Engineering at Google"
    resource: "Winters, Manshreck, and Wright, ch. 14"
---

Production code generalizes; a focused test usually does not need to. Operators,
conditionals, loops, and constructed expected strings force the reader to run a
second program mentally and can reproduce the same bug as the implementation.

Prefer straight-line arrange, act, and assert code with literal expectations.
When checking one conceptual fact genuinely requires iteration, move it into a
narrow assertion helper and preserve an
[independent test oracle](independent-test-oracles.md).
