---
type: concept
title: Bubble Chart Scoping Model
description: >
  An entity-level graphical model of one business process showing fact
  grain and associated dimensions for a non-technical audience, drafted
  by the full team before any detailed table design begins.
sources:
  - title: "The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling, 3rd Edition"
    resource: "The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling, 3rd Edition (Ralph Kimball, Margy Ross), ch. 18"
---

The first design task for a target business process is a high-level
dimensional model diagram — the "bubble chart" — drafted from the bus
matrix starting from its grain declaration. It is an entity-level
graphical model identifying the fact table's grain and associated
dimensions, written for a non-technical audience, and it must be rooted
in the realities of available physical data sources. A single bus-matrix
row may yield multiple bubble charts, each a unique fact table with
unique granularity; keep dimension ordering consistent across charts for
the same process even though each fact table gets its own page.

Draft it with full-team participation, not by an experienced designer
alone presenting afterward — the chart settles scope and granularity
before detail, and choosing dimensions may force rethinking the grain:
if a proposed dimension does not match the fact table's grain, drop the
dimension, change the grain, or consider a multivalued design solution.
Launching detailed design from a straightforward dimension (the date
dimension is the favorite) then builds early momentum into the
table-by-table work captured in the [design
worksheet](dimensional-design-worksheet.md).
