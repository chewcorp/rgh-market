---
type: concept
title: Response Wish Template
description: >
  Mirror a nested response shape with optional inclusion markers so clients can
  select hierarchical subtrees.
sources:
  - title: "Patterns for API Design"
    resource: "Zimmermann et al., ch. 3"
---

A template generalizes a flat [field wish list](response-field-wish-list.md) for
deep or repetitive structures. The request supplies a tree whose optional or
Boolean nodes indicate which nested data the response should contain.

This increases server validation, authorization, and query-planning complexity;
use it only when fixed projections or flat fields cannot meet observed client
needs.
