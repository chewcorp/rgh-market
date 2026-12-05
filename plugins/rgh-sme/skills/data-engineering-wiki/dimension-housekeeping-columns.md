---
type: concept
title: Dimension Housekeeping Columns
description: >
  Non-analytic columns carried on a dimension table to support the load
  process itself — currency flags, effective dates, change hashes, and
  creation/update audit fields.
sources:
  - title: "Star Schema: The Complete Reference"
    resource: "Star Schema: The Complete Reference (Adamson), ch. 17"
---

Every other dimension column is a key or a Type 1/2/3 attribute; housekeeping
columns are the remainder, and they exist for the ETL process, QA, and
forensics — never for end-user consumption:

- **`current_version`** — flags the current row per natural key; also usable
  at fact-load time to pick the right surrogate key (see the [surrogate key
  pipeline](surrogate-key-pipeline.md)).
- **`effective_date` / `expiration_date`** — support point-in-time analysis
  without a separate change-history fact, and likewise usable for surrogate
  key selection during fact loads.
- **`type1_hash` / `type2_hash`** — collapse multi-attribute change
  comparisons to a single hash equality check during dimension processing
  (see [hash-based change detection](hash-based-change-detection.md)).
- **`creation_date`** — when the row was inserted.
- **`update_date`** — when the row was last altered.
- **`update_process`** — which process last touched the row (or whose name,
  when someone hand-corrects a row via SQL).

The `creation_date` / `update_date` / `update_process` trio serves three
concrete uses: QA analysts building automated created/updated counts to
reconcile against source data; DBAs and analysts investigating a
questionable value; and ETL developers building derived or aggregate tables
incrementally, who use these dates the same way changed-data identification
uses source timestamps — processing only new/changed records (see
[incremental dimension change
detection](incremental-dimension-change-detection.md)).

Resist over-engineering this layer: a bitmap column flagging exactly which
fields changed, or a full Type 1 change-log table, adds significant ongoing
ETL burden for dubious value. The fact-table counterpart follows the same
restraint through a foreign key instead of inline columns — see the [audit
dimension](audit-dimension.md).
