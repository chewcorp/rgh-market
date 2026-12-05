---
type: concept
title: Dimensional Design Worksheet
description: >
  A per-table design record carrying attribute definitions, sample
  values, sources, and change-handling rules from workshop agreement to
  ETL handoff, backed by a live issues log and a maintained bus matrix.
sources:
  - title: "The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling, 3rd Edition"
    resource: "The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling, 3rd Edition (Ralph Kimball, Margy Ross), ch. 18"
---

Detailed modeling proceeds table by table, column by column — dimensions
first, then facts — with business representatives engaged on
attributes, filters, groupings, labels, and metrics. The key deliverable
is a design worksheet per dimension and fact table, communicating to
business users, BI developers, and especially ETL developers. Minimum
content: attribute or fact name, description, sample values, and a
slow-change type indicator for every dimension attribute; fact
worksheets additionally identify each foreign-key relationship,
degenerate dimensions, and each fact's additive, semi-additive, or
non-additive rule. The worksheet is the first step toward the
source-to-target mapping the physical design team later fleshes out
with physical names, types, and keys.

Three companion disciplines keep the worksheets honest. An **issues
tracking log** captures open definitions, transformation rules, and data
quality challenges throughout, reviewed and re-assigned at the end of
every session while the team profiles data and consults source experts
between sessions. The **bus matrix stays current** — detailed modeling
surfaces new fact tables, new dimensions, and dimension
splits or combinations, and the matrix is the planning and communication
tool that must reflect them. And **naming is treated as a political
process, not a technical one**: table and column names become the BI
interface, different groups mean different things by the same name, and
the most diplomatic team member — not the most technical — should own
convergence on business-meaningful names.

Validation runs through three review audiences once the team is
confident: IT (walk the bus matrix, then the [bubble
chart](bubble-chart-scoping-model.md), then worksheet details — with
dimensional education up front, not a modeling-discipline debate),
core users where they were not already on the team, and broader
business users (as much education as review, walking example questions
from the requirements document through the model). Final documentation
compiles the project description, high-level diagram, per-table
worksheets, and open issues.
