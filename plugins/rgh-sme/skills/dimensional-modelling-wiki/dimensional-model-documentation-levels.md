---
type: concept
title: Dimensional Model Documentation Levels
description: The three progressively detailed documentation layers for a dimensional design — requirements, top-level stars and conformance matrix, and column-level specs.
sources:
  - title: "Star Schema: The Complete Reference"
    resource: "Star Schema: The Complete Reference (Christopher Adamson), ch. 18"
---

No specialized tooling is required — a word processor, drawing tool, and
spreadsheet suffice, with modeling tools (which also generate DDL) as a
useful option. Design stays fluid from the first interview; the high-level
design stabilizes only once interviews finish (adjustable later at review or
prioritization), and full column-level detail — delegable to DBAs (naming,
types), analysts (definitions), and source experts (data sources) — must be
complete by project end, though reviews and strategy sessions can run before
it is finished.

**1. Requirements** (omissible for a single-subject-area model): business
capability with no tables, columns, or joins. Per subject area, 1–2 pages of
brief tables — area description in business terms, each department/user
group's roles and interests, analytic requirements reading like grain
statements but stating business need rather than technical grain, and
process-by-process measurement with dimensional context. Cross-subject-area
requirements (comparing facts across areas, e.g., orders vs. shipments) are
listed separately with a requirements cross-reference matrix: rows are
business-friendly measurement groups (not yet "fact tables"), columns are
the major linking dimensions only — a business-framed preview of the
conformance matrix that also shows each department its data matters
elsewhere.

**2. Top-level design**: the technical/functional description of each star,
and the likely focus of design reviews. Each star gets ≤2 pages — process,
fact-table type (transaction/periodic/accumulating snapshot, plus
factless/aggregate/derived flags), grain in business terms, facts (calling
out semi-additive and factless ones) and non-additive facts both stored and
computable, all dimension tables including roles and degenerate dimensions,
load frequency, the important requirements-tied
[drilling-across](drilling-across.md) measurements, usage notes (special
join patterns), and project linkage — with a diagram showing every fact
column but only key plus significant dimension columns. Each significant
dimension gets its own definition, natural key (drives load design and
slow-change behavior), significant hierarchies, and usage notes (junk,
mini-dimension, outrigger, special-case rows, bridges). The single most
important artifact is the **conformance matrix**: fact tables × dimension
tables with checkmarks for every usable dimension — including checks under
conformed rollups a fact's own dimension rolls up to, so any shared checked
column directly identifies a valid drill-across pairing — listing only
cross-process dimensions plus drill-across degenerate dimensions, with
per-subject-area matrices supplementing the enterprise one at scale. A
table-relationship diagram is unreadable past ~3 fact tables; the matrix
replaces it.

**3. Detailed design**: column-level plus table-level specs per table in
spreadsheet form. Column-level dimension rows carry name (key/flag/code/
description standards), data type with precision/scale, size for capacity
planning, column type (SK/NK, 1/2 slow-change markers, housekeeping, type 3
and hybrid pairs), business definition doubling as dictionary/help text,
example data, source elements per source, and transformation rules
(pseudo-code/SQL, complex logic pushed to table level); fact columns use
FK/Fact/DD/HK typing with natural-key accompaniment on FK transforms.
Table-level rows cover sources, source-join relationships, processing rules
(including multi-pass logic like accumulating-snapshot milestone selection),
security requirements, load interval, and initial plus annual row counts for
capacity planning.

As presented this is a **logical** design; physical implementation
(materialized views, index-organized tables, indexing, partitioning) may
diverge, and extending the effort to cover physical choices costs time but
avoids redoing the work. Together the three levels scope implementation
projects, specify ETL and reports, support QA, and seed training and data
dictionaries.
