---
type: concept
title: Design Worksheet and Issue Log
description: The per-table design worksheets plus the running issue log that carry a dimensional model from bubble chart to ETL-ready source-to-target mapping.
sources:
  - title: "The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling, 3rd Edition"
    resource: "The Data Warehouse Toolkit (Kimball, Ross), 3rd ed., ch. 18"
---

The key deliverable of detailed dimensional design is a **design worksheet**
per dimension and fact table, communicating the design to business users, BI
developers, and especially ETL developers. Minimum content: attribute/fact
name, description, sample values, and an SCD-type indicator for every
dimension attribute; fact worksheets additionally identify each foreign key
relationship, [degenerate dimension](degenerate-dimension.md), and each
fact's additive / semi-additive / non-additive rule. The worksheet is the
first step toward the source-to-target mapping document, which the physical
design team later fleshes out with physical names, data types, and key
declarations. Capture sources, definitions, and preliminary population rules
for every attribute and metric as the design proceeds, with ongoing
data-profiling of source realities feeding each session.

Alongside the worksheets, maintain a running **issues tracking log** —
issues, definitions, transformation rules, data-quality challenges —
reviewed and re-validated with assignments at the end of every session
(typically owned by the project manager), plus an updated **bus matrix**:
detailed modeling routinely surfaces new fact tables, new dimensions, or
dimension splits and combinations, and the matrix must stay current as the
planning and communication tool. Column and table naming runs through the
whole effort and is "more of a political process than a technical one" —
names surface through the BI tool, so they must make sense to the business
community; use prime word, qualifiers, and class word conventions, and put
the most diplomatic team member on it.

Preparation multiplies the value of both artifacts: staff the effort with
empowered business representatives (no one person knows both requirements
and source idiosyncrasies), a source-system expert, and physical DBA/ETL
representation (so they trade ETL complexity for BI-layer simplicity instead
of applying 3NF instincts or deferring complexity into BI applications);
review business requirements first so the model is not driven by sources
alone; tap or initiate a data-governance function for the conformed
dimension consensus work; work from a spreadsheet early and convert to a
dimensionally-aware modeling tool once the design firms up; profile actual
source content rather than trusting documentation; and meet in two-to-three
hour sessions several days a week (not full days) in a dedicated room, so
the team can research sources and update documentation between sessions.
Final documentation compiles to a project description, the high-level
diagram, one worksheet per table, and open issues.
