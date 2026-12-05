---
type: concept
title: Dimensionalizing Unstructured Events
description: Dividing even freeform high-velocity data into dimensions and facts at the earliest extraction step so it can join conformed analysis.
sources:
  - title: "The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling, 3rd Edition"
    resource: "The Data Warehouse Toolkit (Kimball, Ross), 3rd ed., ch. 21"
---

Think dimensionally even when the source is unstructured: divide the world into [dimension table](dimension-table.md)s and [fact table](fact-table.md)s before any relational destination is involved. A single freeform event — a tweet, a sensor reading, a click — still has who, where, what, and when facets (customer, location, product or event, marketplace condition, provider, session, triggering prior event, outcome) that can be extracted as dimensions around a generic fact.

Do this dimensionalizing at the earliest extraction step, as close to real time as the stream allows, with automated extraction where velocity demands it — and anchor the result with enterprise [durable key](durable-key.md)s and [conformed dimensions](conformed-dimensions.md) so unstructured-origin data can combine with warehouse data in one analysis. Data that never enters a relational database still participates through the same conformed keys.
