---
type: concept
title: Conditional API Request
description: >
  Let a client attach a resource fingerprint so unchanged representations avoid
  redundant processing and transfer.
sources:
  - title: "Patterns for API Design"
    resource: "Zimmermann et al., ch. 3"
---

The provider returns a revision, fingerprint, or protocol validator with a
representation. A later request echoes it as a condition; the provider performs
or returns the representation only when the condition is satisfied. This makes
client caching explicit and saves bandwidth for frequently read, rarely changed
resources.

Define whether the validator applies to the whole resource or a selected
projection. Combining it with response shaping is useful but increases contract
complexity and test cases.
