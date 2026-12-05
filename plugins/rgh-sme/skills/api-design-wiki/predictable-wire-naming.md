---
type: concept
title: Predictable Wire Naming
description: >
  Use the same wire-visible name for the same concept and distinct names for
  distinct concepts throughout an API.
sources:
  - title: "API Design Patterns"
    resource: "Geewax, ch. 3"
---

API names are durable client dependencies, not implementation identifiers that
compile away. A good name is expressive enough for its context, simple enough
to avoid redundant qualifiers, and consistent enough that clients can predict
new fields and operations from prior ones.

Choose one language and technology-appropriate case convention, then enforce it
across resources, fields, methods, and identifiers. Disambiguate overloaded
domain words only when the API actually contains both meanings.
