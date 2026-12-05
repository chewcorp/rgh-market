---
type: concept
title: Factless Fact Table Load
description: >
  Loading a fact table that records dimensional intersections or coverage
  events with no numeric measures — and using coverage-minus-activity for
  "did not happen" analysis.
sources:
  - title: "The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling, 3rd Edition"
    resource: "The Data Warehouse Toolkit (Kimball, Ross), ch. 2"
---

Some events are defined only by which dimensions co-occur at an instant —
student attended class (day, student, teacher, location, class keys, no
numeric measure). The load appends one row per observed intersection; there
is no measure column to aggregate, only counts of rows or distinct keys.

Two load patterns:

- **Activity recording** — insert a row whenever the intersection happens in
  source or operational feeds, same as a sparse transaction fact table without
  facts.
- **Coverage analysis** — maintain a **coverage** factless table listing every
  intersection that *should* happen (every student-class-day combination
  enrolled, say) and an **activity** table listing intersections that *did*
  happen; "did not happen" rows are the set difference. The coverage table is
  often built from dimension cross-products or enrollment master data rather
  than from events, so its load is a bulk generate-and-insert distinct from
  the activity stream.

Factless tables still run through the [surrogate key
pipeline](surrogate-key-pipeline.md) and obey the same NOT NULL foreign-key
rules as measured facts. Avoid pairing a factless event table 1:1 with every
Type 2 dimension version if the event adds no independent grain — see
[insert-only history pattern](insert-only-history-pattern.md) for loading
change context as a dimension attribute instead.
