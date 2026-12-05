---
type: concept
title: Test Change Response
description: >
  Existing tests should change only when required behavior changes, not for
  refactoring, additive features, or bug fixes.
sources:
  - title: "Software Engineering at Google"
    resource: "Winters, Manshreck, and Wright, ch. 14"
---

Use the production-change category as a brittleness diagnostic:

- pure refactoring should leave tests unchanged;
- a new feature should add tests without rewriting unrelated ones;
- a bug fix should add the previously missing case; and
- an intentional behavior change may update existing expectations.

If the first three routinely force broad test edits, the suite encodes
unintended implementation contracts. Retarget those tests at
[layer-relative observable behavior](layer-relative-observable-behavior.md).
