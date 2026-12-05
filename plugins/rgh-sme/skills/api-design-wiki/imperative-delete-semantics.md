---
type: concept
title: Imperative Delete Semantics
description: >
  Treat standard deletion as an action on an existing resource rather than a
  declarative assertion of absence.
sources:
  - title: "API Design Patterns"
    resource: "JJ Geewax, ch. 7"
---

Under imperative semantics, the first successful delete removes the resource
and a repeated delete fails because there is no longer a target. This makes
standard delete non-idempotent even though the final state remains absence.

The contract therefore needs an explicit retry and deduplication strategy for
ambiguous network outcomes; clients cannot infer from a later not-found error
whether the earlier deletion succeeded.
