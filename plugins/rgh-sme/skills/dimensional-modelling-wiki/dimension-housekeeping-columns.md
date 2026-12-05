---
type: concept
title: Housekeeping Columns
description: Non-user-facing columns and a load-info dimension that support ETL, QA, and forensics without burdening business queries.
sources:
  - title: "Star Schema: The Complete Reference"
    resource: "Star Schema: The Complete Reference (Christopher Adamson), ch. 17"
---

Every [dimension-table](dimension-table.md) column is otherwise a [surrogate key](surrogate-key.md), [natural key](natural-key.md), or type 1/2/3 attribute — housekeeping columns are the exception: metadata for ETL, reporting support, and QA, never for end-user consumption.

Standard dimension housekeeping columns:

- **`current_version`** — filters to current rows; also usable when loading facts to pick the right surrogate key.
- **`effective_date` / `expiration_date`** — support point-in-time analysis without a separate change-history fact table (see [slowly changing dimension type 2](slowly-changing-dimension-type-2.md)); also usable for surrogate key selection during fact loads.
- **`type1_hash` / `type2_hash`** — streamline change identification during ETL by reducing multi-attribute comparisons to a single hash-value comparison.
- **`creation_date` / `update_date` / `update_process`** — when the row was inserted, last altered, and by which process (or whose hand-correction). QA analysts build automated created/updated counts from these to compare against source data; analysts investigating a questionable element trace it the same way; ETL developers building derived or aggregate tables use the dates for incremental changed-data identification.

Resist over-engineering here: a bitmap flagging exactly which fields changed, or a full type-1-change log table, adds significant ETL burden for dubious value.

## Fact rows get a housekeeping dimension, not housekeeping columns

Adding per-row creation/update metadata directly to [fact-table](fact-table.md) rows is undesirable because fact tables accumulate rows far faster than dimensions and the extra bytes multiply. Instead add a **housekeeping dimension** (e.g. `LOAD_INFO`) holding `process_name`, `process_execution_date`, `records_processed`, `records_rejected`, and other ETL execution statistics, referenced from each fact row via a `load_key` — if a fact row is later altered, its `load_key` is simply replaced. Unlike an [audit dimension](audit-dimension.md), which carries data-quality indicators business users may legitimately query, the housekeeping dimension exists for ETL support, QA, and data forensics; for load recency and completeness surfaced to users, see [fact state table](fact-state-table.md). And don't generalize the pattern into a change-log-for-any-table solution — it duplicates metrics likely already captured in ETL tool logs, at the expense of the load process itself.
