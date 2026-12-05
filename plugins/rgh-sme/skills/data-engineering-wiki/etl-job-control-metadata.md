---
type: concept
title: ETL Job Control Metadata
description: >
  What a metadata-driven job scheduler must capture beyond firing tasks on a
  clock — dependencies, readiness events, duration history, and escalation hooks.
sources:
  - title: "The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling, 3rd Edition"
    resource: "The Data Warehouse Toolkit (Kimball, Ross), ch. 19"
---

Running a warehouse pipeline "lights out" depends on a single metadata-driven
control layer — ideally the ETL tool's own scheduler, otherwise production
cron plus hand-coded glue — that understands more than start times. Minimum
services:

- **Job definition with dependencies** — explicit step relationships so a
  failed customer-dimension load blocks downstream sales-fact loads that would
  reference keys that don't exist yet. This is the batch analogue of
  [orchestration vs. plain scheduling](orchestration-vs-scheduling.md).
- **Time- and event-based scheduling** — kickoff on a clock *or* when an
  external condition is true: general-ledger close completed, a file landed,
  a database flag flipped, a message queue drained to a checkpoint.
- **Run metadata capture** — step name, start time, duration, rows processed;
  stored in a queryable database (not only flat text logs) so trend graphs and
  SLA dashboards are cheap to build.
- **Notification on failure** — auto-escalate through a tiered support path
  (operations → DBA → pipeline owner → developer) without requiring a human
  to poll log files; each alert logged as process metadata for later pattern
  analysis.

A **workflow monitor** consumes that metadata: pending/running/completed/
suspended status, error summaries, and alerts when a job's duration deviates
significantly from its historical norm — the starting point for performance
triage. Common ETL bottlenecks to check before rewriting SQL: missing indexes
on source or intermediate queries; optimizer-unfriendly syntax; RAM thrashing;
RDBMS sorts; slow transformation steps; excessive I/O; redundant
write-then-read cycles; rebuilding [aggregates](aggregate-table-load-consistency.md)
from scratch instead of incrementally; applying CDC filters too late;
untapped parallelism; unnecessary transaction logging on bulk updates;
network transfer overhead.

Version control and promotion (dev → test → production) belong in the same
operational envelope: snapshot pipeline logic and metadata, assign master
version numbers, and script every back-room operation (schema deploy, index
changes, parameter updates, backup/restore) in lower environments before
production — in compliant settings, archive the ETL context version alongside
the data backup it produced.
