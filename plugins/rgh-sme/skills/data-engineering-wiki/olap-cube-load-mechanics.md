---
type: concept
title: OLAP Cube Load Mechanics
description: >
  Loading an OLAP cube from a relational dimensional schema after
  conventional ETL completes, and why Type 1 dimension overwrites are
  especially costly at this layer.
sources:
  - title: "The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling, 3rd Edition"
    resource: "The Data Warehouse Toolkit (Kimball, Ross), ch. 19"
---

An OLAP server adds server-side hierarchy and calculation intelligence on top
of dimensional data — an extension of the relational warehouse, not a
competitor to it. OLAP tools generally don't handle referential integrity or
cleansing themselves, so cubes should load **after** conventional ETL has
finished: the relational dimensional schema is the preferred source, not raw
operational extracts.

Load-time obligations specific to cubes:

- **Hierarchy integrity must be enforced before cube load.** OLAP engines
  are often more sensitive to broken or ragged hierarchies than relational
  star schemas — hierarchy validation belongs in the ETL path (see
  [hierarchy bridge incremental
  maintenance](bridge-table-incremental-maintenance.md) for ragged trees), not
  as a surprise discovered at cube-build time.
- **Type 2 SCDs fit cubes well** — a new surrogate key is just a new member;
  historical facts stay keyed to the member version that was correct at event
  time without special cube logic.
- **Type 1 overwrites fit cubes poorly.** A history-restating overwrite on a
  dimension attribute used in the cube can force background reprocessing,
  corrupt cached aggregates, or require dropping and rebuilding the cube
  entirely — the same aggregate-invalidation problem as
  [SCD Type 1/3 overwrite load
  mechanics](scd-overwrite-load-mechanics.md), but often more expensive
  because cube rebuilds are coarse-grained. Prefer loading cubes from
  dimensions whose volatile attributes are either Type 2–versioned or isolated
  in [mini-dimensions](mini-dimension-load-mechanics.md) rather than
  overwritten in place on attributes the cube hierarchies depend on.

Treat pre-built [aggregate tables](aggregate-table-load-consistency.md) and
OLAP cubes as sibling performance layers over the same atomic base data —
both must stay consistent with the fact and dimension tables they summarize,
and both should be taken offline or rebuilt when a Type 1 change invalidates
their rollups.
