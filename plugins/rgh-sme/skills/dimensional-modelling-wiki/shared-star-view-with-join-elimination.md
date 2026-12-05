---
type: concept
title: Shared Star View with Join Elimination
description: Wrapping a star in one multidimensional view with declared constraints so the optimizer skips unreferenced dimension joins per query.
sources:
  - title: "Data Modeling with Snowflake"
    resource: "Data Modeling with Snowflake (Serge Gershkovich), ch. 12"
  - title: "Data Modeling with Snowflake"
    resource: "Data Modeling with Snowflake (Serge Gershkovich), ch. 11"
---

A central [fact table](fact-table.md) joined to many [dimension table](dimension-table.md)s can be wrapped in one shared multidimensional view carrying declared primary-key/foreign-key constraints with the `RELY` property (declared for the optimizer, unenforced on standard tables). When a user's query touches only some dimensions, the optimizer eliminates the unreferenced dimension joins entirely — one shared view serves every consumer regardless of which dimensions they need, without each query paying for the full star join.

Lay this foundation in the physical model: declare the PK/FK/UNIQUE constraints with `RELY` up front even though only `NOT NULL` is enforced — there is no cost to `RELY` on tables that genuinely honor their declared uniqueness, so set it by default. A foreign key can also reference an alternate key (`UNIQUE` constraint), not just a primary key — often overlooked, and what lets other tables reference a natural or business key directly even when the referenced table's primary key is a [surrogate key](surrogate-key.md).

Name the view after its content (`CUSTOMER`, `DIM_DATE`), not its object type — no `_V`/`_VIEW` suffix — so the backing object can pivot between view, table, and materialized view as volume and query patterns change without breaking downstream references; the transformational logic itself does not change across that pivot.

Two correctness guards: declare only constraints that reflect reality — a wrong foreign key can trick the optimizer into an incorrect elimination — and remember an `INNER JOIN` also filters. Do not use inner joins merely to fetch descriptive attributes, since fact rows lacking a matching dimension row silently disappear; prefer `LEFT JOIN` from the fact outward when unmatched rows must survive.
