---
type: concept
title: Junk Dimension Load Mechanics
description: >
  Building and maintaining a small dimension table from leftover fact-row
  flag and text attributes, either pre-materialized or assembled on-the-fly
  during fact processing.
sources:
  - title: "The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling, 3rd Edition"
    resource: "The Data Warehouse Toolkit (Kimball, Ross), ch. 19"
---

A junk dimension collects low-cardinality text and flag attributes that
would otherwise clutter a fact table into one small dimension keyed by the
*combination* of those attribute values. From a load perspective it behaves
like a lookup table the fact pipeline resolves against, but the rows are
defined by whatever combinations actually appear in the data rather than
by a master entity list from a source system.

Two build strategies, chosen based on whether the combination space is
bounded:

- **Pre-built** — when the row count is fixed and known up front (a small
  set of mutually exclusive flags, say), materialize every valid combination
  once before fact loading starts. Fact rows then only ever look up existing
  keys.
- **On-the-fly during fact processing** — when the combination space isn't
  fully known: assemble the attribute set from each incoming fact row, compare
  it against existing junk-dimension rows, and if no match exists, insert a
  new row with a freshly assigned surrogate key before resolving the fact's
  foreign key. This is the same "mint a row the first time a combination is
  seen" instinct as [mini-dimension load
  mechanics](mini-dimension-load-mechanics.md), but the inputs come from the
  fact table's leftover attributes rather than from a parent dimension's
  volatile attribute cluster.

Either way, the junk dimension participates in the same
[surrogate key pipeline](surrogate-key-pipeline.md) as any other dimension
the fact references — the load must finish junk-dimension maintenance before
the fact rows that depend on it are written.
