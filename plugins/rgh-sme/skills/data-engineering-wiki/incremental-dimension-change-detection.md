---
type: concept
title: Incremental Dimension Change Detection
description: >
  Finding new and changed dimension rows on each load cycle without scanning
  every column of every existing row when the dimension is large.
sources:
  - title: "The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling, 3rd Edition"
    resource: "The Data Warehouse Toolkit (Kimball, Ross), ch. 20"
  - title: "Star Schema: The Complete Reference"
    resource: "Star Schema: The Complete Reference (Adamson), ch. 17"
---

Incremental dimension processing reuses most of the same business rules as a
historic dimension load, but must identify what's new or changed since the
last cycle without reprocessing the entire master table every night. The
underlying pressure is slow-change processing itself: in the worst case
every source record pays up to three dimension lookups (new-record, Type 1,
Type 2), each potentially comparing dozens of attributes — so optimize by
reducing the volume processed and simplifying the comparisons, in that
order. Parallelization multiplies whatever those two buy but doesn't remove
the bottleneck on its own.

**Extract posture:**

- Sometimes a single current master file is the dimension source; sometimes
  raw operational feeds mix dimensional and fact data and need splitting
  first.
- Pulling a **full current snapshot** and diffing in the transformation step
  is simplest but expensive for very large dimensions — every unchanged row
  still pays a lookup cost.
- Best case: the extract delivers **only changed rows**, especially when the
  source system flags insert/update/delete type.

**Changed-data identification (CDI) before the load:** when the source can't
deliver only changed rows itself, identify new/changed records *before* the
full slow-change comparison runs rather than comparing every source record
against the dimension — a 200,000-row nightly customer file where under 1%
of rows actually changed drops from 200,000 comparisons to under 2,000. The
mechanisms overlap [change data
capture](change-data-capture.md) — source-system change logs or timestamps,
triggers or stored procedures on relational sources, native database logging
— plus a staging-area diff of this extract against the prior one, which is
fast over sorted datasets. Weigh the benefit against the cost before
building it: CDI development and maintenance effort, added load on the
source system, and the size of the processing window — for small dimensions,
full-dimension processing without CDI is often cheaper overall. In a CIF
architecture the EDW already logs and timestamps changes, which eases CDI
for mart loads, but the work still happened upstream (as part of maintaining
the EDW) and may shrink the window left for the dimensional layer.
Real-time loads benefit the same way: CDI avoids a per-transaction
dimensional check dragging on every fact insert.

**Detecting new rows:** look up each incoming natural key against the master
dimension's natural key (not the surrogate key). Lookup failures are new
members — insert them. For Type 2 dimensions, set the new row's effective
date to when the member appeared (often "yesterday" for nightly processing)
and the end date to a far-future sentinel, never NULL — comparisons against
NULL behave unpredictably across engines.

**Detecting changed rows:** column-by-column comparison between incoming and
stored rows is straightforward but slow beyond roughly a million rows with
many tracked columns. Prefer [hash-based change
detection](hash-based-change-detection.md) with separate `hash_type1` and
`hash_type2` columns, or set-difference operators (`EXCEPT` and equivalents)
where the RDBMS implements them efficiently. Pin the dimension — or just the
columns used in comparisons — in memory while the load runs so those lookups
are cheap; cost scales with rows and columns cached, and rows the load
itself inserts or changes must be kept current in the cache too (see
[hash-based change detection](hash-based-change-detection.md) for why
caching only natural key, hash, and surrogate key makes this practical for
wide dimensions).

**Deleted source members:** don't delete the dimension row — historical fact
rows likely still reference it. Mark inactive, filter at query time, or rely
on Type 2 expiring the current row; hard deletes orphan facts.

Once a change is confirmed, route it through the appropriate SCD technique
([Type 1 overwrite](scd-overwrite-load-mechanics.md) or [Type 2
append](insert-only-history-pattern.md)) rather than assuming the incoming
stream contains only new or changed rows — unchanged records can appear in
the feed and should no-op cheaply after the hash or column comparison step.
