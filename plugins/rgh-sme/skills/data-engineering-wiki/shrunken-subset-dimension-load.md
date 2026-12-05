---
type: concept
title: Shrunken Subset Dimension Load
description: >
  Building a conformed rollup dimension as a subset of rows and columns from
  a base dimension, without borrowing surrogate keys from example base rows.
sources:
  - title: "The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling, 3rd Edition"
    resource: "The Data Warehouse Toolkit (Kimball, Ross), ch. 19"
---

A shrunken subset dimension is a [conformed
dimension](conformed-dimension-publish-subscribe.md) that carries only a
subset of rows and/or columns from a fuller base dimension — month rolled up
from day, region rolled up from store, product category without SKU detail.
Aggregate fact tables and OLAP cubes typically join to shrunken dimensions
rather than the full base grain.

Load rules that keep conformance intact:

- **Build from the base dimension, not independently from source.** Derive
  the subset by selecting and rolling up rows already loaded into the base
  dimension so labels, hierarchies, and business rules can't drift between
  the atomic and rollup stars — the same "source from your own base star"
  discipline as [aggregate table load
  consistency](aggregate-table-load-consistency.md).
- **Generate primary keys independently.** Never borrow a surrogate key from
  an "example" base-dimension row to represent the rolled-up member — if that
  base row is later retired or re-keyed under Type 2 history, every aggregate
  pointing at the borrowed key breaks. Mint a fresh surrogate key for each
  shrunken-dimension row even when its descriptive content is derived from a
  specific base row.
- **Detect which base rows changed since the last rollup run** using
  housekeeping columns on the base dimension (`date_created` /
  `date_modified` or equivalent) so incremental aggregate maintenance only
  revisits base rows that actually changed, rather than re-rolling the entire
  base table every cycle.
