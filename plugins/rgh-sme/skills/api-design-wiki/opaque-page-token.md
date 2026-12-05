---
type: concept
title: Opaque Page Token
description: >
  Hide pagination resume state so storage and traversal strategies remain
  evolvable.
sources:
  - title: "API Design Patterns"
    resource: "JJ Geewax, ch. 21"
---

A page token may carry an offset, last-seen key, snapshot identifier, or other
server state, but clients must treat it as an indivisible string. Encoding
alone does not provide opacity when clients can decode and depend on its
structure; protect the contents against inspection and tampering.

Document token lifetime. Expiration is recoverable by restarting traversal,
but callers need to know how promptly a multi-page operation must proceed.
