---
type: concept
title: Request-ID Collision Detection
description: >
  Distinguish a genuine retry from accidental reuse of a client-generated
  deduplication identifier.
sources:
  - title: "API Design Patterns"
    resource: "JJ Geewax, ch. 26"
---

Store a canonical request fingerprint beside every cached response. On a cache
hit, compare the incoming request fingerprint with the stored one. A match is a
retry; a mismatch is an identifier collision and should return a conflict
rather than an unrelated cached response.

Fingerprinting validates reuse of an explicit ID. It should not itself select
which otherwise independent requests are duplicates.
