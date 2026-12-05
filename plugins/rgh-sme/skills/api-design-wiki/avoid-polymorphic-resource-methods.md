---
type: concept
title: Avoid Polymorphic Resource Methods
description: >
  Do not make one generic operation target unrelated resource types merely
  because their current method signatures coincide.
sources:
  - title: "API Design Patterns"
    resource: "Geewax, ch. 16"
---

A wildcard `DeleteResource` assumes every resource has identical deletion
semantics now and will evolve uniformly forever. Soft deletion, validation,
authorization, and lifecycle rules commonly diverge, turning the shared method
into an evolution constraint.

Polymorphism belongs on a genuinely common
[resource](polymorphic-resource-selection.md), whose methods then dispatch by
subtype. Keep unrelated resource operations explicit even when that repeats
surface syntax.
