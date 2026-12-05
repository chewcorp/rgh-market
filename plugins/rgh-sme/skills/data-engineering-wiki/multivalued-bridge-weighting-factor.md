---
type: concept
title: Multivalued Bridge Weighting Factor
description: >
  Choosing and loading a weighting column on a multivalued-dimension bridge
  table so facts split correctly across simultaneous dimension members at
  query time.
sources:
  - title: "The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling, 3rd Edition"
    resource: "The Data Warehouse Toolkit (Kimball, Ross), ch. 19"
---

When a dimension legitimately takes **multiple simultaneous values** at the
fact table's lowest grain and the grain can't absorb those values directly
(healthcare diagnoses on one encounter, sales commissions split across reps,
variable-depth hierarchies via a bridge), the ETL team builds a bridge table
linking one fact grain row to many dimension members. See
[hierarchy bridge incremental
maintenance](bridge-table-incremental-maintenance.md) for ragged-hierarchy
trees; multivalued bridges solve a related but distinct problem — one fact,
many peers at the same level.

Two load decisions with no universal default:

- **Unique group vs. reuse an identical set.** When the same combination of
  multivalued members appears on another fact row, the load can either create
  a fresh bridge-group row or point both facts at an existing identical
  group. Reuse saves space but requires reliable equality detection on the
  member set; uniqueness simplifies lookup at the cost of duplicate bridge
  rows.
- **Weighting factor for reporting.** Bridge tables often carry a weighting
  column so additive facts divide correctly when a user filters to one member
  — sometimes a familiar allocation percentage (commission splits that must
  sum to 100%), sometimes a number with no obvious rational basis, which
  makes the weighting choice a business decision the load implements, not a
  technical default. Getting this wrong double-counts or under-counts in
  rollups even when the bridge structure itself is correct.

If the multivalued dimension itself has Type 2 history, the bridge must be
**time-varying** too — a patient's diagnosis set at admission may differ from
the set recorded at discharge, and the bridge rows need effective dates (or
separate bridge versions) aligned to those dimension versions, not just a
static many-to-many map.
