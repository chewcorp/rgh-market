---
type: concept
title: Response Field Wish List
description: >
  Let a client name the flat set of response fields it needs for one operation.
sources:
  - title: "Patterns for API Design"
    resource: "Zimmermann et al., ch. 3"
---

A wish list reduces transfer when different clients need different projections
of a large resource. Represent the selection as a bounded, validated field list
and return only authorized requested elements.

Validate unknown names and impose complexity limits; client-controlled shaping
must not expose fields outside the caller's permissions or become a denial-of-
service vector. For deeply nested projections, use a
[response wish template](response-wish-template.md).
