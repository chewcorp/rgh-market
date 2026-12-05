---
type: concept
title: Concurrency Rate Limit
description: >
  Cap simultaneous in-flight requests separately from requests per time window
  when bursts threaten shared service capacity.
sources:
  - title: "Patterns for API Design"
    resource: "Zimmermann et al., ch. 9"
---

A monthly quota does not prevent a client from spending its entire allowance in
one burst. A concurrent-request cap or short-window rate prevents that burst from
degrading other clients even when the long-term quota remains unused.

Document whether excess requests queue or fail and provide retry timing under
the [rate-limit contract](rate-limit-contract.md).
