---
type: concept
title: Unknown Field-Mask Tolerance
description: >
  Ignore mask paths absent from the current schema so clients and servers from
  adjacent versions can interoperate.
sources:
  - title: "API Design Patterns"
    resource: "Geewax, ch. 8"
---

A mask may originate from an older or newer schema. Treat an unmatched path as
undefined rather than rejecting the whole request, allowing compatible evolution
when fields appear or disappear.

This tolerance applies to mask selection, not arbitrary filter expressions:
filters should remain [strictly validated](strict-filter-validation.md) because
their semantics drive record selection and sometimes deletion.
