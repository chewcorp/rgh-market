---
type: concept
title: Units in Wire Fields
description: >
  Encode a primitive measurement's unit in its field name or replace the
  primitive with a typed structured value.
sources:
  - title: "API Design Patterns"
    resource: "Geewax, ch. 3"
---

Fields such as `size` or `impulse` are unsafe when clients can reasonably infer
bytes, pixels, seconds, pounds-force seconds, or newton seconds. Names such as
`sizeBytes` make mismatched operations visibly non-substitutable.

For multipart values, prefer a named message with unit-bearing components over
a formatted string. Units are wire semantics and must appear in the API
description as well as implementation comments.
