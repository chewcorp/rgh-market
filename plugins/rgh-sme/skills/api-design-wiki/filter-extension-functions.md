---
type: concept
title: Filter Extension Functions
description: >
  Add well-scoped named functions to a filter language instead of overloading
  its core operators with ambiguous wildcard behavior.
sources:
  - title: "API Design Patterns"
    resource: "Geewax, ch. 22"
---

Operations such as suffix matching, substring extraction, or domain-specific
classification should appear as explicit functions with documented arguments
and result types. This avoids magic characters and escaping rules that loosen
the whole grammar.

Functions remain subject to [hermetic evaluation](hermetic-filter-evaluation.md)
and bounded runtime. Their names make exceptional capability visible and allow
the base [string filter grammar](string-filter-expression.md) to remain small.
