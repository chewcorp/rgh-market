---
type: concept
title: Polymorphic Subtype Payload
description: >
  Model subtype-specific data with dedicated optional fields or a tagged union
  rather than erasing meaningful distinctions into generic slots.
sources:
  - title: "API Design Patterns"
    resource: "Geewax, ch. 16"
---

A common `content` field is appropriate when variants share a natural concept,
such as text or media content. When field meaning differs—radius, side length,
base, and height—use a union of subtype-specific structures so names retain
their domain semantics.

Abstract only as far as clients can still understand and validate the payload.
Schema constraints and language tooling may justify separate optional fields
when unions are unavailable.
