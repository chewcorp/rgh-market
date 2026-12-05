---
type: concept
title: Invoice Line Profit and Loss
description: A line-item invoice fact table laid out as a top-to-bottom P&L from gross value down to contribution, with every dollar value stored extended.
sources:
  - title: "The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling, 3rd Edition"
    resource: "The Data Warehouse Toolkit (Kimball, Ross), 3rd ed., ch. 6"
  - title: "The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling, 3rd Edition"
    resource: "The Data Warehouse Toolkit (Kimball, Ross), 3rd ed., ch. 15"
---

For any company shipping products or billing for services, invoicing — where
customers, products, and profitability components meet — is typically the
most powerful place to start a DW/BI project. The [fact-table](fact-table.md)
grain is the individual invoice line item, reusing conformed date (in
multiple roles), customer, product, and deal dimensions so users can
[drill across](drilling-across.md); warehouse and shipper are new
dimensions, and the order number appears as a second
[degenerate dimension](degenerate-dimension.md) when one order maps to each
line. Service-level analysis layers on milestone dates (as role-playing date
dimensions), additive on-time 0/1 counters, lag metrics, and qualitative
assessment attributes.

With activity-based costing or a robust ERP, the line-item facts arrange
into a **P&L statement** from undiscounted product value down to
**contribution** (called contribution, not profit, since G&A costs are
absent):

- **Quantity shipped**, **extended gross amount** (quantity × list price),
  **extended allowance and discount amounts** (deal-related off-invoice
  allowances and volume/payment discounts, described in the deal dimension;
  header-level allowances must be [allocated](allocated-facts.md) down to
  line level or product contribution slices are meaningless).
- **Extended net amount** (gross less allowances and discounts — everything
  above this line appears on the customer-facing invoice; everything below
  is internal).
- **Extended fixed and variable manufacturing costs** (variable cost possibly
  activity-based, or a committee-set standard), **extended storage and
  distribution costs**, and finally the **contribution amount** (net less all
  costs above).

Every dollar value is **extended** (unit rate × quantity) to keep facts
[additive](additive-fact.md): averages are computed by summing extended
values first, then dividing by summed quantities — never by averaging unit
prices directly. The payoff is a P&L inside a dimensional frame of dates,
customers, products, and causal factors, where changing the
constrain/group dimension alone re-slices customer, product, or deal
profitability with the same report shape.

Granular P&L is harder to source than it looks: ERP systems often cannot
capture costs at line-item granularity, each cost type may need its own
extraction program (ten cost facts → potentially ten ETL pipelines), and the
DW/BI team should assess source feasibility in detail before committing —
including resisting being saddled with driving organizational consensus on
activity-based costing as a side project. Where patience allows,
profitability is tackled as a consolidated model only after revenue and cost
components have been sourced and delivered separately.

## Cross-channel profitability, including web

The same line-item P&L pattern extends to cross-channel (store, telesales,
web) profitability: build it as an extension of the sales-transaction grain —
one row per line item sold — rather than on the clickstream session grain,
which would force allocating costs to sessions with no clear product
involvement or resulting sale. Website system costs enter as one more
infrastructure cost allocation (by pages per product line, pages visited, or
actual web purchases). Derived columns (net revenue, gross profit) should be
physically stored when users or BI tools read the fact table directly, to
avoid miscalculation risk; they may stay computed in a view only when every
access path goes through that view.
