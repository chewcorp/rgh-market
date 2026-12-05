---
type: concept
title: Hermetic Filter Evaluation
description: >
  Evaluate a filter from one resource alone so matching never triggers remote
  lookups or unbounded cross-resource work.
sources:
  - title: "API Design Patterns"
    resource: "Geewax, ch. 22"
---

The conceptual evaluator should accept only an expression and one candidate
resource. It may inspect embedded fields but must not dereference identifiers,
query related collections, or call external systems. This bounds latency and
cost while avoiding freshness and availability dependencies inside a list scan.

If clients need predicates over related data, embed the needed value in the
resource, introduce a purpose-built search operation, or remodel the
relationship rather than hiding joins inside
[server-side filtering](server-side-list-filtering.md).
