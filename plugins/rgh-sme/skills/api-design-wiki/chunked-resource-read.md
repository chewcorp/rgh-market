---
type: concept
title: Chunked Resource Read
description: >
  Apply cursor pagination within one oversized resource when a single
  representation is unsafe to transfer at once.
sources:
  - title: "API Design Patterns"
    resource: "JJ Geewax, ch. 21"
---

Return a bounded chunk, a continuation token, and metadata identifying how the
chunk contributes to the assembled representation. Continue until the next
token is empty.

The read should represent one consistent resource version. If the resource
changes mid-traversal and no snapshot can be preserved, abort rather than
silently assembling chunks from different versions.
