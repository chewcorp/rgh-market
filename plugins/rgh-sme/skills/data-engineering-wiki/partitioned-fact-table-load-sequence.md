---
type: concept
title: Partitioned Fact Table Load Sequence
description: >
  The ordered steps for bulk-loading a large partitioned fact table with
  minimal downtime — disable constraints and indexes, load, rebuild, re-enable.
sources:
  - title: "The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling, 3rd Edition"
    resource: "The Data Warehouse Toolkit (Kimball, Ross), ch. 20"
---

When a fact table is large enough that load performance dominates the
maintenance window, treat the load as a deliberate sequence rather than a
single INSERT statement. A common pattern for partitioned fact tables:

1. **Disable foreign-key / referential-integrity constraints** between the
   fact table and its dimension tables for the duration of the load — RI checks
   on every row during bulk insert are often the dominant cost.
2. **Drop or disable fact table indexes** (including any that fight the load
   order) so the engine writes heap/partition files without maintaining
   secondary structures per row.
3. **Load data using fast-load / bulk-load techniques** with an experimentally
   chosen batch size (10k, 100k, or 1M rows are common starting points —
   tune to row width and available memory). Prefer loading multiple time
   partitions in parallel when the hardware and partition layout allow it.
4. **Create or re-enable fact table indexes** after the data is present —
   building an index on a full partition in one pass is usually cheaper than
   maintaining it incrementally during insert.
5. **Stitch together table partitions** if the load landed in staging
   partitions that must be attached or swapped into the main table.
6. **Confirm each dimension table has a unique index on its surrogate key
   column** — the post-load RI re-enable step and any join-based validation
   depend on it.
7. **Re-enable foreign-key constraints** between fact and dimension tables.

This sequence assumes dimensions are fully current before fact loading starts
— see [surrogate key pipeline](surrogate-key-pipeline.md) ordering rules.
For incremental loads where only the newest partition is empty, steps 1–3
may still apply to that partition alone even when fast-load APIs refuse to
run against a populated, indexed table as a whole — see [periodic snapshot
load mechanics](periodic-snapshot-load-mechanics.md) for consolidating daily
partitions into weekly or monthly ones when 365 new partitions per year is
too many for long-history tables.
