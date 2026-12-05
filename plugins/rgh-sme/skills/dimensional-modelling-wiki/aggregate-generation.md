---
type: concept
title: Aggregate Generation
description: Tooling that builds and maintains aggregate fact tables or cubes from developer-specified summarization levels, supplying the maintenance half of aggregate invisibility.
sources:
  - title: "Star Schema: The Complete Reference"
    resource: "Star Schema: The Complete Reference (Christopher Adamson), ch. 15"
---

The complement to [aggregate navigation](aggregate-navigator.md) is **aggregate generation**: tools that create and maintain [aggregate fact table](aggregate-fact-table.md)s or [olap-cube](olap-cube.md)s from developer-specified summarization levels, ranging from command-line utilities to GUIs. Relational DBMSs commonly support this via materialized views or materialized query tables; some DB/OLAP products generate multidimensional cubes the same way.

These tools embed a native understanding of dimensional concepts — facts, dimensions, [surrogate key](surrogate-key.md)s, [natural key](natural-key.md)s, [slowly changing dimension](slowly-changing-dimension.md) behavior — and can walk a developer through specifying and then auto-maintaining an aggregate. The trade-off is surrendering fine-grained control over *how* the aggregate is maintained; some teams instead build and maintain aggregates by hand as part of ETL for that reason.

## Hierarchy-based generation tools

Summarizing dimensional data does not require an attribute hierarchy, but many generation tools are built around them — an aggregate can be defined by circling the desired level in each dimension's hierarchy (month rather than day, brand rather than product, territory rather than salesrep). Hierarchy-based tools often also need to know, per level, which attributes appear there and optionally which subset uniquely identifies an instance of that level (for example, `brand_code` plus `brand_name` identify a brand, while `brand_manager` is a [slowly changing dimension type 1](slowly-changing-dimension-type-1.md) attribute that just gets overwritten). Don't let hierarchy-centric tooling narrow what's summarizable: brands need not roll cleanly into categories, and even a single non-hierarchical attribute (product color, say) can define a valid aggregate — it may just require extra work to fit a hierarchy-based tool.

## When generation isn't enough

A summary that transforms the base star's structure or introduces non-conforming content — a new fact, a filtered subset, a transposed layout — is not an [aggregate fact table](aggregate-fact-table.md) in the conformance sense; it's a [derived schema](derived-schema.md) and needs its own distinctly named facts and query shape. For example, precomputing only order lines over $500 yields `high_value_order_dollars`, not a conforming rollup of `order_dollars`.
