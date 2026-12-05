---
type: concept
title: Semantic Layer Minimal Design
description: Keeping the BI semantic layer thin on new designs so business names and combinations live in the schema, not in tool metadata.
sources:
  - title: "Star Schema: The Complete Reference"
    resource: "Star Schema: The Complete Reference (Christopher Adamson), ch. 16"
---

A SQL-generating BI tool builds queries from configured metadata — a **semantic layer** mapping a business view ("things available to report on") onto physical tables, joins, and columns — rather than from hand-written SQL. The rule of thumb for a new [star schema](star-schema.md): the design should require a minimal semantic layer. Heavy reliance on BI-layer transforms to make a design understandable signals shortcomings in the underlying schema; renaming, virtual-attribute, and subquery features are best reserved for patching legacy stars.

Avoid pushing these into the tool layer on new designs:

- **Renaming attributes.** Tools can present friendly names distinct from column names, but attribute names in a good dimensional design should already be business-understandable — mixed-case, no underscores — so every tool sees the same names.
- **Virtual attributes.** Concatenating or deriving values at query time (full name from first plus last, extended dollars from quantity times price) saves storage but hurts performance whenever the result is used to constrain, aggregate, sort, or [drill across](drilling-across.md), and the combination is then available only in that one tool. Incorporate useful redundant combinations into the ETL and schema so they can be indexed and shared.
- **Behavioral subqueries.** Classifying members from historical facts (high-volume versus low-volume customers) via generated subqueries is slow and hard to reuse; precompute a commonly used classification as a behavioral dimension in ETL instead, keeping tool subqueries for speedy deployment or infrequent one-offs.

Do use the semantic layer for what only it can do well: defining [non-additive fact](non-additive-fact.md)s as ratios of sums with per-query aggregation scope, isolating [role-playing dimension](role-playing-dimension.md) aliases so the generator joins the right foreign key, organizing presentation (folders, trees, relocated [degenerate dimension](degenerate-dimension.md)s, subdivided large dimensions), and hiding [surrogate key](surrogate-key.md)s and ETL housekeeping columns from users. Multiple semantic layers over the same conformed schema are legitimate — one per perspective, join path, or skill level — as long as each is built on [conformed dimensions](conformed-dimensions.md) and [conformed facts](conformed-facts.md).
