---
type: concept
title: Fact Table Surrogate Key Uses
description: >
  Why assigning a sequential integer primary key to each loaded fact row pays
  off for load recovery, corrections, and parent/child fact designs beyond
  mere tradition.
sources:
  - title: "The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling, 3rd Edition"
    resource: "The Data Warehouse Toolkit (Kimball, Ross), ch. 19"
---

A fact table surrogate key is a single-column integer assigned sequentially
during load, independent of any dimension — useful though not strictly
required. Four concrete pipeline uses:

1. **Recovery and backout** — when a large load halts unexpectedly, constrain
   on the contiguous surrogate key range written in the failed pass to resume
   from the last committed key or delete every row from that pass without
   touching earlier successful loads. Pairs with checkpointed commits of
   modest batch sizes and a [recovery/restart
   design](idempotent-and-replayable-jobs.md) that doesn't assume "rerun the
   whole file" is safe.
2. **Unambiguous row identity** — identify one fact row without assembling a
   composite of every dimension foreign key plus degenerate keys, which is
   awkward in error logs and correction workflows.
3. **Two-phase mutations** — implement updates as [insert then
   delete](table-load-patterns.md): insert the corrected row alongside the
   original (both keyed by distinct surrogate keys), then delete the old row
   in a second step — safer than in-place UPDATE when a failure mid-pass
   must not leave neither version present.
4. **Parent/child fact tables** — the parent fact's surrogate key appears as
   a foreign key on line-level child facts alongside the shared dimension
   keys, linking header and line grains without denormalizing every header
   attribute onto each line.

These uses are why Kimball-style ETL specs recommend outfitting large fact
tables with a sequentially assigned surrogate key even when the dimensional
model's grain is already unique on business keys alone.
