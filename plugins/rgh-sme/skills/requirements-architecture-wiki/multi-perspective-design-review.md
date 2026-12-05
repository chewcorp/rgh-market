---
type: concept
title: Multi-Perspective Design Review
description: >
  A mandatory architecture review that judges a dimensional design from
  five stakeholder perspectives — user, report developer, ETL developer,
  DBA, CIO — because no single role sees all of a design choice's costs.
sources:
  - title: "Star Schema: The Complete Reference"
    resource: "Star Schema: The Complete Reference (Christopher Adamson), ch. 18"
---

Accepting an expert modeler's draft design without review is a grave
mistake: no single correct design exists, and real choices — dimension
grouping, outriggers, hybrid slow change, bridge tables, accumulating
snapshots versus query-time correlation, core versus custom stars,
derived tables — are made throughout, sometimes deliberately deviating
from best practice for pragmatic reasons. Those decisions must not rest
with the data architect alone. Final authority sits with the business
and IT sponsors; the architect facilitates and presents trade-offs.

Five perspectives must be in the room, because each sees a cost the
others discount:

- **User** — what business questions can and cannot be answered; the
  primary concern.
- **Report developer** — query and report complexity, often inversely
  related to ETL impact.
- **ETL developer** — load-process impact, including choices that serve
  more users at higher build cost.
- **DBA** — maintenance, performance, indexing, parallelism, and physical
  structures.
- **CIO** — short- and long-term cost in dollars and people.

The review runs in presentation format with hard copies, facilitated by
the lead designer, in a fixed sequence: project scope and roles first,
then a high-level model review cross-referencing fact tables by
dimension tables, then a detailed dimension-design walkthrough, then a
detailed fact-table-design walkthrough. Beyond buy-in, the review tests
completeness and surfaces relative complexity — which feeds directly
into implementation prioritization. When a candidate design stalls
earlier, a fact/dimension cross-reference matrix built from interview
notes groups facts by shared dimensionality to reveal candidate fact
tables before the review ever convenes.
