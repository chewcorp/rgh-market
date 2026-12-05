---
type: concept
title: Mixed Embedded and Linked Representation
description: >
  Embed the related fields needed on the common path and link to the remaining
  resource for on-demand retrieval.
sources:
  - title: "Patterns for API Design"
    resource: "Zimmermann et al., ch. 7"
---

Pure embedding overfetches for diverse clients; pure linking adds latency for
data almost everyone needs. A mixed contract can inline a bounded summary while
providing a link to the authoritative full resource.

Define which copy is authoritative, how stale the embedded summary may be, and
whether clients can request alternate projections with a
[field wish list](response-field-wish-list.md). Do not duplicate mutable fields
without a clear freshness policy.
