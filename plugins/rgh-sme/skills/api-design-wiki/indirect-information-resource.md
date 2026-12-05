---
type: concept
title: Indirect Information Resource
description: >
  Introduce a lookup or transfer resource when participants must be decoupled
  from current location or simultaneous availability.
sources:
  - title: "Patterns for API Design"
    resource: "Zimmermann et al., ch. 3"
---

A link-lookup resource resolves stable references to current endpoint
addresses, reducing direct location coupling at the cost of another dependency
and call. A data-transfer resource stores messages for later retrieval,
decoupling participants in time and location at the cost of latency, storage,
ownership, and lifecycle concerns.

Use these intermediaries only when their decoupling benefit outweighs the
extra endpoint and consistency complexity.
