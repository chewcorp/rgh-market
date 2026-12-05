---
type: concept
title: SCD Type 5 Mini-Dimension Outrigger Load
description: >
  Embedding a Type 1 foreign key to the current mini-dimension row inside
  the base dimension so current volatile attributes are reachable without
  joining through the fact table.
sources:
  - title: "The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling, 3rd Edition"
    resource: "The Data Warehouse Toolkit (Kimball, Ross), ch. 19"
---

[Type 4](mini-dimension-load-mechanics.md) splits rapidly changing attributes
into a separate mini-dimension keyed by attribute combination, with both the
parent dimension key and the mini-dimension key carried on each fact row.
**Type 5** adds a Type 1 outrigger on the base dimension itself: a foreign
key column pointing at whichever mini-dimension row is *current* for that
parent entity, so analysts can read today's demographic bands (or similar)
directly from the dimension row without traversing a fact table.

Load obligations this creates beyond ordinary Type 4 processing:

- **Add and maintain the outrigger column on every copy of the base
  dimension** the pipeline publishes — not only the presentation copy but
  any staging or conformed replica downstream consumers read.
- **Overwrite the outrigger key in place whenever the entity's current
  mini-dimension combination changes**, across all historical Type 2 rows
  for that entity if the base dimension is also versioned — this is a Type 1
  propagation step tied to mini-dimension churn, with the same aggregate-
  invalidation risk as any other [Type 1
  overwrite](scd-overwrite-load-mechanics.md) on an attribute used in
  rollups.
- **Keep the fact table's mini-dimension foreign key event-accurate** while
  the outrigger tracks current state — facts loaded at event time still
  resolve to the mini-dimension row that was in effect then; the outrigger is
  a convenience for dimension-only browsing, not a substitute for the fact's
  own mini-dimension key.

Type 5 is worth the extra load complexity only when users routinely need
current volatile attributes from the dimension alone; otherwise Type 4 on
the fact table is simpler to maintain.
