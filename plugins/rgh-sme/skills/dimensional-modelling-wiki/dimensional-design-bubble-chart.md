---
type: concept
title: Dimensional Design Bubble Chart
description: The entity-level high-level graphical model drafted from one bus matrix row to lock scope and grain before detailed table-by-table design begins.
sources:
  - title: "The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling, 3rd Edition"
    resource: "The Data Warehouse Toolkit (Kimball, Ross), 3rd ed., ch. 18"
---

Dimensional modeling is iterative, not linear: preparation, then an initial
high-level graphical model from the bus matrix fixing scope and
[fact-table](fact-table.md) [grain](grain.md), then dimension-by-dimension
detail, then fact tables, then review and validation — each pass more
detailed, repeatedly tested against business needs. A typical
single-business-process model takes three to four weeks, shrinking sharply
when pre-existing conformed dimensions let the effort focus almost
exclusively on the fact table's metrics.

The first design task is the high-level bubble chart for the target business
process, drafted with full-team participation from the bus matrix (business
process selection itself is settled during requirements gathering and bus
matrix prioritization). The bubble chart is an entity-level diagram naming
the fact table's grain and its associated dimensions for a non-technical
audience, and it must stay rooted in available physical sources. A single
bus matrix row may yield several bubble charts — each a unique fact table at
a unique grain. Keep dimension ordering consistent across a process's bubble
charts, even though each fact table gets its own page.

Choosing dimensions frequently forces a grain rethink: if a proposed
dimension does not match the fact table's grain, either drop the dimension,
change the grain, or consider a multivalued design (see
[bridge table](bridge-table.md)). Detailed design then proceeds table by
table, column by column — starting with dimensions (the date dimension is a
favorite opener for early momentum), then facts, since declaring the grain
crystallizes which metrics belong — with business representatives engaged on
attributes, filters, groupings, labels, and metrics, and with
[slowly changing dimension](slowly-changing-dimension.md) techniques circled
back to per attribute once the tables are drafted. If an outside expert
facilitates, insist they facilitate *with* the team rather than vanishing
and returning with a finished design, so the team understands the trade-offs
and can carry the model forward. See
[design worksheet and issue log](design-worksheet-and-issue-log.md) for the
deliverables this process produces, and
[dimensional design review](dimensional-design-review.md) for how the result
is validated.
