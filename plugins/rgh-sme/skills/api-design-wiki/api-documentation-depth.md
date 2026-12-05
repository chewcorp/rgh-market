---
type: concept
title: API Documentation Depth
description: >
  Increase API-description detail as client teams become more distant, numerous,
  long-lived, or unknown to the provider.
sources:
  - title: "Patterns for API Design"
    resource: "Zimmermann et al., ch. 9"
---

A same-team solution-internal API can rely on some shared context; a public or
cross-organization API cannot. Unknown clients need parameter constraints,
errors, examples, lifecycle policy, support ownership, compliance information,
and quality guarantees without access to implementation code or tribal
knowledge.

Avoid both underspecification that forces reverse engineering and elaboration
that exposes internals or creates redundant maintenance. Choose detail by client
risk and contract longevity.
