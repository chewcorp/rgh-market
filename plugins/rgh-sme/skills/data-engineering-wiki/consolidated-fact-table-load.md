---
type: concept
title: Consolidated Fact Table Load
description: >
  Combining same-grain facts from multiple business processes into one fact
  table to simplify cross-process analysis at the cost of heavier ETL.
sources:
  - title: "The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling, 3rd Edition"
    resource: "The Data Warehouse Toolkit (Kimball, Ross), ch. 2"
---

When two measurement processes share the **same grain and conformed
dimensions** — sales actuals and sales forecasts at the same product/store/day
grain, for example — maintaining separate fact tables forces analysts into
[drill-across](fact-to-fact-join-cardinality-trap.md) queries to compare them.
A **consolidated fact table** loads both process measures into one physical
table (often distinguished by a process dimension or row-type indicator).

Load trade-offs:

- **ETL burden increases** — two (or more) extract/transform paths must
  converge on identical grain, identical [conformed
  facts](conformed-dimension-publish-subscribe.md) definitions, and
  compatible dimension keys before insert. Any divergence in business rules
  between processes shows up as non-comparable columns in one table.
- **BI burden decreases** — actual-vs-forecast (or similar) analysis becomes
  a filter or pivot on one table instead of merging two result sets.

Use this when cross-process metrics are queried together frequently enough
to justify the integration work; otherwise keep separate process-centric fact
tables and drill across only when needed.
