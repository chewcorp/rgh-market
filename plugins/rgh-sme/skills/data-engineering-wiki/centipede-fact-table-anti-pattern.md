---
type: concept
title: Centipede Fact Table Anti-Pattern
description: >
  Why exploding every hierarchy level or low-cardinality flag into its own
  dimension foreign key on a fact table creates an unmaintainable load and
  query surface — and what to do instead.
sources:
  - title: "The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling, 3rd Edition"
    resource: "The Data Warehouse Toolkit (Kimball, Ross), ch. 2"
---

A **centipede fact table** sprinkles foreign keys to many separate
single-level dimensions that are really fixed-depth levels of one hierarchy
(date, month, quarter, and year each as its own dimension, for example), or
embeds numerous keys to individual low-cardinality flag/text attributes
instead of rolling them into one [junk
dimension](junk-dimension-load-mechanics.md).

Pipeline and consumption costs:

- Every hierarchy level needs its own [surrogate key pipeline](surrogate-key-pipeline.md)
lookup and conformance check on every fact load.
- Drill-across and filter semantics fragment — users must know which level
  key to use for which question.
- Type 2 or conformed-dimension changes ripple across many redundant keys
  instead of one parent dimension row.

**Fix at design/load time:** collapse fixed-depth hierarchies to the lowest
useful grain in a single dimension table (attributes for month, quarter, year
on the date dimension row, not separate dimension tables). Move leftover
flags and small text codes into a junk dimension keyed by combination. The
fact table keeps one foreign key per genuinely independent entity, not one per
column that happened to look like a dimension.
