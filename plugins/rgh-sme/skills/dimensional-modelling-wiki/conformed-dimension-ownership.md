---
type: concept
title: Conformed Dimension Ownership
description: The dimension-manager and fact-provider responsibilities that keep one conformed dimension consistent everywhere it is used, including versioned simultaneous release.
sources:
  - title: "The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling, 3rd Edition"
    resource: "The Data Warehouse Toolkit (Kimball, Ross), 3rd ed., ch. 19"
---

A [conformed dimension](conformed-dimensions.md) must have a single
consistent source: a **dimension manager**, the centralized authority that
prepares and publishes it (there may be several managers, each owning
different dimensions). The manager implements the descriptive labels agreed
with data stewards and stakeholders; issues new rows with new surrogate
keys for new source data and for
[type 2](slowly-changing-dimension-type-2.md) changes; edits rows in place
for type 1/type 3 changes without changing keys; bumps the dimension's
**version number** on any type 1/type 3 change; and replicates the revised
dimension to all fact-table providers simultaneously. Every conformed
dimension row carries that version number, and
[drilling-across](drilling-across.md) queries use it to verify they are
aligning consistent dimension releases. Centralized management is easiest on
one machine and one tablespace; across machines or DBMSs it needs careful
simultaneous-release coordination.

Each **fact provider** owns the administration of one or more fact tables
and receives conformed dimensions from the managers — drill-across
participation requires conformed dimensions by definition. On each release
the provider downloads or locally reprocesses dimension records (new/current
and new/postdated) to update the surrogate-key pipeline maps; adds new fact
rows after natural-to-surrogate replacement; corrects fact rows for errors,
accumulating-snapshot progression, and late dimension changes; takes
inconsistent [aggregates](aggregate-fact-table.md) offline and recalculates
them — incrementally if the dimension version did not change, fully
(including history) if it did; quality-assures base and aggregate tables;
brings the updated tables online; and informs users of dimension version
changes, postdated records, and historical aggregate restatements.
