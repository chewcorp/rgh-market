---
type: concept
title: Kimball DW/BI Layered Architecture
description: >
  The four-layer Kimball pattern — sources, ETL back room, dimensional
  presentation area, BI front room — and why cleansing work belongs in ETL
  rather than repeated in every consumer.
sources:
  - title: "The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling, 3rd Edition"
    resource: "The Data Warehouse Toolkit (Kimball, Ross), ch. 1"
---

The Kimball DW/BI architecture splits responsibility across four components:

1. **Operational source systems** — systems of record optimized for
   transaction throughput, not analytic query; they retain little history and
   rarely share conformed master data without deliberate integration (
   [master data management](master-data-management.md) or enterprise ERP).
2. **ETL system** — everything between sources and the queryable presentation
   area: extract, [cleansing and conforming](centralized-cleansing-logic.md),
   surrogate key assignment, dimension flattening, and fact loading. ETL is
   often dominated by sorting and sequential file processing rather than
   relational joins. Normalized staging structures are acceptable **only** as
   back-room aids to ETL — never as user-query targets, since they sacrifice
   the presentation area's understandability and performance goals.
3. **Presentation area** — dimensional schemas (stars or cubes) holding
   **atomic detail** plus performance aggregates, organized around **business
   process measurement events**, integrated via [conformed
   dimensions](conformed-dimension-publish-subscribe.md) on the enterprise bus.
   Aggregates supplement; they never replace granular facts locked in
   normalized structures elsewhere.
4. **BI applications** — ad hoc query, parameterized reports, advanced
   analytics, and sometimes [reverse ETL](reverse-etl.md) uploads back to
   operational systems.

**Restaurant metaphor:** ETL is the back-room kitchen — standardized prep,
consistency, and food-safety rules applied once before service. The
presentation area and BI tools are the dining room — what patrons experience.
A well-run warehouse **front-loads work into ETL** that would otherwise be
repeated by every business user in every report ("make the sauce once in the
kitchen, not differently at each table").

**Agile delivery alignment:** iterative project scoping should take **one
business process at a time**, not a dashboard spanning several. The enterprise
bus matrix maps processes to conformed dimensions — the architectural master
plan that keeps agile increments from becoming incompatible stovepipes. Once
major dimensions (date, customer, product, …) sit on the shelf, new process
loads focus mainly on fact tables, which shortens time-to-market for later
iterations.

Common **dimensional modeling myths** the architecture rejects: atomic detail
is mandatory (summary-only marts can't survive ad hoc drill-down); models are
enterprise-scoped via conformed dimensions, not departmental silos; billion-
row fact tables are normal; designs anchor on stable measurement processes,
not a fixed "top ten reports" list; conformed dimensions enable integration —
failure to use the bus architecture, not dimensional modeling itself, produces
standalone marts.

Alternative architectures ([independent data
marts](stovepipe-mart-etl-redundancy.md), [Inmon
CIF](kimball-bus-vs-inmon-cif-architecture.md), hybrid EDW-plus-dimensional
presentation) trade governance cost against speed and reconciliation burden —
see those notes for when each pattern fits.
