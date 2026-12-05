---
type: concept
title: Request-ID Deduplication
description: >
  Make non-idempotent operations safely retryable by associating a client
  request identifier with the original response.
sources:
  - title: "API Design Patterns"
    resource: "JJ Geewax, ch. 26"
---

Accept a client-generated request ID on operations where duplicate execution
is unsafe. On first use, execute the operation and cache its complete response;
on a retry with the same ID, return that response without executing again.

The ID must come from the client because only it knows which call is a retry.
A missing ID should opt out of deduplication, while a malformed ID should be
rejected. Do not derive the key from request content: identical requests may be
intentional separate operations.
