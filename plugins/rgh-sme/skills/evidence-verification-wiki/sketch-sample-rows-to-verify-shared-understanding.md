---
type: concept
title: Sketch Sample Rows to Verify Shared Understanding
description: >
  Instantiating an abstract model with concrete sample rows and values exposes
  grain and meaning disagreements that verbal agreement hides.
sources:
  - title: "The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling, 3rd Edition"
    resource: "The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling, 3rd Edition (Kimball, Ross), ch. 11"
---

# Sketch Sample Rows to Verify Shared Understanding

When reviewers agree verbally on a design, sketch sample rows with actual data
values on the whiteboard and check that everyone reads them the same way.

Abstract declarations hide divergent interpretations: a team can unanimously
approve "one row per bill per month" while half the room pictures one row per
service line on the bill — each carrying its own metrics — and the other half
pictures one rolled-up row. A single sketched row per interpretation collapses
the ambiguity instantly, because values force the grain question ("what does
one row mean?") into a form no one can nod past.

The technique generalizes beyond data models: any claim about structure should
survive instantiation with a concrete case before it is accepted. It is the
review-time counterpart of defining [checkable claims](defining-checkable-claims.md)
— a claim reviewers cannot instantiate is a claim they cannot verify.
