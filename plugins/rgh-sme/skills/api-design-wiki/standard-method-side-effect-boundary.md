---
type: concept
title: Standard Method Side-Effect Boundary
description: >
  Preserve predictable standard methods by excluding unrelated state changes
  and fallible external work.
sources:
  - title: "API Design Patterns"
    resource: "JJ Geewax, ch. 7"
---

A standard method should perform only the operation named by its contract.
Creating an email may persist a draft, but should not also send it through an
external service. Likewise, a read should not depend for success on updating a
counter.

Move distinct state transitions or external effects behind a
[custom method](custom-method-boundary.md). This boundary prevents retries and
partial failures from turning familiar resource operations into surprising
workflows.
