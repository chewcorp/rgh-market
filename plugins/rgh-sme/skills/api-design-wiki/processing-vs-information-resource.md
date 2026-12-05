---
type: concept
title: Processing vs Information Resource
description: >
  Choose whether an endpoint primarily exposes application activity or
  mediates access to domain information.
sources:
  - title: "Patterns for API Design"
    resource: "Zimmermann et al., ch. 3"
---

A processing resource wraps commands or computations. An information-holder
resource represents data and coordinates its creation, retrieval, mutation,
and deletion while hiding implementation details. Make the role explicit
because it shapes state, caching, scaling, coupling, and operation semantics.

Do not derive endpoint boundaries mechanically from backend entities. Start
from cohesive business capabilities, aggregate boundaries, or processes so a
data-oriented API does not become chatty or expose backend coupling.
