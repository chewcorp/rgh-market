---
type: concept
title: Preposition Name Smell
description: >
  Prepositions in resource or operation names often reveal a combinatorial
  representation problem that response shaping should solve instead.
sources:
  - title: "API Design Patterns"
    resource: "Geewax, ch. 3"
---

Names such as `BookWithAuthorAndPublisher` multiply as clients request different
embedded combinations. The noun is no longer a stable resource; the name encodes
one view of it.

Keep the resource name stable and use a [field wish list](response-field-wish-list.md),
view, or expansion mechanism. Prepositions are legitimate when they express an
actual domain relation or unit, but should trigger this design check.
