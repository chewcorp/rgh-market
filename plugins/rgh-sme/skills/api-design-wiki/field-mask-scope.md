---
type: concept
title: Field-Mask Scope
description: >
  Use field masks for partial resource retrieval and update, not as a relational
  query or arbitrary document-transformation language.
sources:
  - title: "API Design Patterns"
    resource: "Geewax, ch. 8"
---

Partial update support is essential to a standard PATCH contract; without it,
the operation is replacement. Partial retrieval is optional and justified only
for sufficiently large or expensive resources.

Do not extend masks into joins, computed predicates, or complex array edits.
Choose a query language or an explicit patch format when the use case exceeds
field selection.
