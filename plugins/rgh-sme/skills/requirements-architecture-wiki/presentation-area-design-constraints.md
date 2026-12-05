---
type: concept
title: Presentation Area Design Constraints
description: >
  Four non-negotiable constraints on the queryable layer of a
  decision-support system — dimensional, atomic, process-centric, and
  conformed — that keep independently built models combinable instead of
  stovepiped.
sources:
  - title: "The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling, 3rd Edition"
    resource: "The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling, 3rd Edition (Ralph Kimball, Margy Ross), ch. 1"
---

Data in the queryable presentation area of a decision-support system —
all the business ever sees and touches — must satisfy four constraints,
or independently built models stop combining:

1. **Dimensional** — presented, stored, and accessed in star schemas or
   OLAP cubes, not normalized structures off-limits workarounds.
2. **Atomic** — detailed grain first, aggregates only as supplements.
   Storing summaries dimensionally while atomic detail stays locked in
   normalized models strands every unpredictable ad hoc question;
   atomic grain is practically impervious to surprise.
3. **Business-process-centric** — structured around measurement events
   (orders, invoices, service calls), never around the report of the day
   or a single department. One atomic sales fact table serves sales,
   marketing, logistics, and finance; departmental copies guarantee
   irreconcilable numbers.
4. **Conformed to the enterprise bus** — sharing conformed dimensions
   built and maintained as centralized persistent master data in the
   ETL back room, per the [conformance matrix](conformance-matrix.md).
   Without shared dimensions a dimensional model is an isolated
   stovepipe that cannot drill across to any other.

The restaurant metaphor states the enforcement mechanism: the ETL
kitchen does consistency and integrity work once, out of patrons' sight,
so the dining room stays comfortable — front-room work repeated by
every business user is traded for back-room work done once by ETL
staff. The myths this rules out are all variations on premature
narrowing: dimensional models are only for summaries, only departmental,
unscalable, only for predictable usage, or unintegrable. Each fails the
same way — a pre-aggregated, departmental, report-shaped model builds an
analytic brick wall the first time an unasked question arrives.
