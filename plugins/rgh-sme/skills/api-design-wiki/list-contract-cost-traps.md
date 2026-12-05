---
type: concept
title: List Contract Cost Traps
description: >
  Avoid list-response promises whose cost grows disproportionately as storage
  becomes distributed.
sources:
  - title: "API Design Patterns"
    resource: "JJ Geewax, ch. 7"
---

Exact total counts and global sorting can be cheap on a small data set yet
become expensive cross-shard coordination later. Prefer an explicitly named
estimate when a count is necessary, and add global sorting only when its value
justifies its long-term implementation cost.

Filtering is different: without it, clients must transfer and process unwanted
resources. Provide server-side filtering whose implementation can be pushed
down toward storage.
