---
type: concept
title: Complete and Concise Tests
description: >
  A clear test shows every input relevant to its result while hiding setup that
  cannot affect the behavior under examination.
sources:
  - title: "Software Engineering at Google"
    resource: "Winters, Manshreck, and Wright, ch. 14"
---

A test is complete when its body contains the information needed to understand
why it reaches its result, and concise when it omits distracting construction
detail. Opaque helpers that hide decisive values make a test incomplete; walls
of irrelevant constructor arguments make it non-concise.

Expose behavior-relevant values directly and move only irrelevant setup behind
helpers with sensible defaults. Override a shared default in the individual test
whenever that value matters to the behavior.
