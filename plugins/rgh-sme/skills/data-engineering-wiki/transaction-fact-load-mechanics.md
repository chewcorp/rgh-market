---
type: concept
title: Transaction Fact Load Mechanics
description: >
  Loading the largest, most detailed fact table type — one row per measurement
  event — with CDC input, time partitioning, and restart-friendly audit keys.
sources:
  - title: "The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling, 3rd Edition"
    resource: "The Data Warehouse Toolkit (Kimball, Ross), ch. 19"
---

A transaction fact table's grain is a measurement event at an instant — an
invoice line, a scanner read, a web click. It is usually the largest and most
detailed table in a dimensional model, fed by
[change data capture](change-data-capture.md) or equivalent extract streams
and loaded with dimensional foreign keys resolved through the
[surrogate key pipeline](surrogate-key-pipeline.md).

Load mechanics specific to this type:

- **Pure append of current records is the easy case** — bulk load new rows,
  partition by time (activity date or equivalent) so queries and maintenance
  can prune to recent slices, and keep indexes aligned with the partition key.
- **Include an audit key, sequential load ID, or load timestamp on each row**
  so a halted load can resume from a reliable point or be backed out by
  constraining on a contiguous key range — the same recovery role as a
  [fact table surrogate key](fact-table-surrogate-key-uses.md).
- **Corrections to already-loaded rows** use the [two-phase correction
  pattern](table-load-patterns.md): insert corrected rows first without
  touching originals, then delete the old rows in a separate step — feasible
  only when the fact table has a sequentially assigned surrogate key so both
  versions can coexist briefly.
- **[Late-arriving facts](late-arriving-data.md)** need historical surrogate
  key resolution (effective-date bracketing on Type 2 dimensions), not
  mapping everything to today's current key.

Transaction loaders are typically insert-only at scale; periodic and
accumulating snapshot loaders handle period balances and in-flight process
status instead — see [periodic snapshot load
mechanics](periodic-snapshot-load-mechanics.md) and [accumulating snapshot
load mechanics](accumulating-snapshot-load-mechanics.md).
