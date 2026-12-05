---
type: concept
title: Resource or Value Type
description: >
  Promote a concept to a resource only when clients need to identify and operate
  on it independently of its owner.
sources:
  - title: "API Design Patterns"
    resource: "Geewax, ch. 4"
---

Giving every domain concept an identifier and full CRUD lifecycle multiplies
methods and forces lifecycle decisions that clients may never need. A one-to-one
component or small bounded collection can be a nested value type when it is
always read and changed with its owner.

Independent atomic interaction is the decisive signal for a resource. Even then,
a small bounded concept may remain inline when the simpler contract serves all
known clients.
