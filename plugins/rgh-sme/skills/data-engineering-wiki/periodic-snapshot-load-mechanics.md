---
type: concept
title: Periodic Snapshot Load Mechanics
description: >
  Loading a fact table whose grain is a repeating time period rather than an
  individual event, including the hot-rolling current-period pattern that
  keeps the open period continuously updated.
sources:
  - title: "The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling, 3rd Edition"
    resource: "The Data Warehouse Toolkit (Kimball, Ross), ch. 19"
---

A periodic-snapshot fact table's grain is a standard repeating period — day,
week, month — not an individual transaction. One date column (typically a
foreign key to the date dimension) represents the period; the table is
uniformly dense: even when nothing happened in a period, a row is usually
inserted with zero or null measures (account balances, inventory levels, and
monthly financial reporting are the canonical cases).

Load mechanics that differ from a transaction-grain loader:

- **Period-end batch vs. hot rolling snapshot.** Traditionally the whole
  period is loaded en masse at period close. Many organizations instead
  maintain a **hot rolling periodic snapshot** — end-of-period rows plus a
  continuously updated "most current balance" row through the open period.
  This is what the [real-time partition
  pattern](real-time-partition-pattern.md) implements for periodic grain: the
  static table holds closed periods; the hot partition is the developing
  current month, merged wholesale when the period closes.
- **Insert/update mix similar to transaction loaders**, but rows cluster in
  the most recent time partition when delivered promptly — the current period
  is the only slice that routinely sees updates rather than pure appends.
- **Complex period-end calculations** can make hot rolling hard to implement
  when the balance at period close depends on external processing that only
  completes at close — in that case, keep the rolling slice to provisional
  interim values and treat the period-end batch as authoritative.

Periodic snapshots pair naturally with transaction fact tables covering the
same process: the snapshot gives period-level balances or status; the
transaction table retains event-level detail. See
[accumulating snapshot load mechanics](accumulating-snapshot-load-mechanics.md)
for the third fact-table type, where a single row is destructively updated
across process milestones instead of one row per period.
