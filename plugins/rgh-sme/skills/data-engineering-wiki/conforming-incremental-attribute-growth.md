---
type: concept
title: Conforming Incremental Attribute Growth
description: >
  Growing cross-process dimension consistency one shared attribute at a time
  rather than waiting for a fully unified master dimension before any mart ships.
sources:
  - title: "The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling, 3rd Edition"
    resource: "The Data Warehouse Toolkit (Kimball, Ross), ch. 19"
---

Conforming aligns column content across dimensions that represent the same
real-world entity in different business processes — invoice facts and
customer-service facts both need a customer dimension, but their source
systems often maintain separate, inconsistent customer databases. Two
dimensions are **conformed** once they share at least one attribute with the
same name and the same contents; full semantic alignment across every column
can grow incrementally from there.

The agile load pattern this enables:

- Start with a **single conformed attribute** both processes can agree on
  (customer category, say) — add it nondisruptively to each process's
  customer-facing dimension without waiting for a complete golden record.
- Expand the shared attribute list over time (city, state, country) and add
  more participating processes as stewards sign off on each label set.
- The conforming subsystem itself is largely built from
  [deduplication and survivorship](deduplication-and-survivorship.md) plus
  standardization — structurally identical, deduplicated, filtered, standardized
  rows — before [dimension managers](conformed-dimension-publish-subscribe.md)
  publish the result to subscribing fact providers.

This is the load-side complement to the enterprise bus matrix: conformed
dimensions are what make independent process-centric marts integrable without
a single physical enterprise warehouse table — but each conformed attribute
still requires explicit ETL to combine sources, apply survivorship rules, and
replicate the revised dimension to every consumer on the same schedule.
