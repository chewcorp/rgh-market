---
type: concept
title: Attribute Bridge Table
description: A bridge between a dimension row and an outrigger holding its multivalued attribute, with a primary-member flag for novice-safe access and dimension-level slow-change handling.
sources:
  - title: "Star Schema: The Complete Reference"
    resource: "Star Schema: The Complete Reference (Christopher Adamson), ch. 9"
---

A **multi-valued attribute** occurs when a small subset of a dimension's
attributes takes more than one value for a single member — customers with
several phone numbers, accounts with several holders, companies operating in
several industries. When the values cannot be flattened into fixed
single-valued role columns (see [bridge table](bridge-table.md) for the
three flattening conditions), the values live in a separate outrigger table
with its own surrogate key, and a bridge table holding a group key plus one
row per outrigger value in the group sits between the dimension and the
outrigger: the dimension row joins to the bridge via the group key, and the
bridge joins to the outrigger via the outrigger key. Groups of any size work
(including singleton groups for single-valued members), and the outrigger
value filters and groups fact queries directly — at the cost of ETL that
must detect and manage groupings.

## Double-counting and the primary-member flag

Joining through the bridge repeats each fact once per matching outrigger
value — a $10,000 order from a company in two industries shows as $10,000
under both industries. That is correct for an **impact report** but dangerous
if grand-totaled. The standard mitigation marks exactly one row per group as
primary (a flag on the bridge, or equivalently a primary-value column
directly on the dimension row): filtering on "Primary" guarantees one match
per dimension row, so ordinary users get safe access through a
primary-filtered view while only trained developers touch the unfiltered
bridge for impact reporting. See
[weighted vs. impact reports](weighted-vs-impact-reports.md) for the
reporting discipline and
[bridge semantic layer configurations](bridge-semantic-layer-configurations.md)
for how to expose the two access levels in BI tooling.

## Slow-change handling across three layers

Group membership is conceptually part of the dimension itself — the group in
the bridge and outrigger is a characteristic of the dimension member:

- **Outrigger change**: a type 1 relabel in place is unremarkable, but a
  type 2 change to the outrigger (an industry split into a new versioned
  row) ripples — every dimension row referencing the old value needs its own
  type 2 change plus a new bridge group, or prior facts lose their correct
  historical association.
- **Group-membership change** (a company drops one industry, adds another):
  a type 1 response repoints the dimension row's group key; a type 2
  response issues a new dimension row referencing a new group, leaving the
  old group linked to prior facts. Flag the group key as a type 2 attribute
  in dimension documentation. A timestamp on the *dimension* row captures the
  grouping's effective period; timestamping bridge rows adds no information
  here (unlike a [bridge table](bridge-table.md) sitting directly between
  fact and dimension, where bridge timestamps are the mechanism).
- **Unrelated dimension change**: an ordinary type 2 change to the member
  creates a new dimension row that simply reuses the same existing group key.

## Naming and structural variants

When the outrigger itself represents real-world groups (committees, unions),
avoid calling the bridge a "group" table — the word then collides with the
outrigger's own groups and confuses everyone. With only one or two
multivalued attributes, the outrigger can be folded directly into the bridge
(group) table at the cost of redundant value storage plus consistency and
indexing care. For tool compatibility see
[bridge table tooling workarounds](bridge-table-tooling-workarounds.md); like
a dimension bridge, an attribute bridge structurally resembles a
[factless fact table](factless-fact-table.md), and the rule against joining
fact tables must be deliberately relaxed for the bridge-to-fact join, whose
Cartesian effect is intentional there.
