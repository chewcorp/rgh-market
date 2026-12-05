---
type: concept
title: Metadata Freshness Policy
description: >
  State whether each metadata value is immutable, recomputed per response, or
  valid only until a defined expiration condition.
sources:
  - title: "Patterns for API Design"
    resource: "Zimmermann et al., ch. 6"
---

Original creator metadata can be permanent, while counters, pagination state,
or analysis summaries may become stale quickly. Without an explicit currentness
rule, clients cannot tell whether semantic mismatch is data, cache, or contract
failure.

Include revision or expiry information where consumers must act on freshness,
and avoid publishing volatile metadata whose maintenance cost exceeds its
processing value.
