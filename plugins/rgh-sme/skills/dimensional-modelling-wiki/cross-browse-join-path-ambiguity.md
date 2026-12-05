---
type: concept
title: Cross-Browse Join Path Ambiguity
description: Why a fact-free query across two shared dimensions cannot pick its own join path, and the semantic-layer fixes that disambiguate it.
sources:
  - title: "Star Schema: The Complete Reference"
    resource: "Star Schema: The Complete Reference (Christopher Adamson), ch. 16"
---

A [browse query](browse-query.md) touching two dimensions with no facts in scope — which products were ordered on which days — is a **cross-browse**: when the two dimensions are shared by more than one star, there is more than one join path between them (via order facts or via shipment facts), and a SQL generator cannot infer which process the user means from the requested attributes alone. [Factless fact table](factless-fact-table.md)s raise the same ambiguity, since a promotions star and an orders star can offer the same product-plus-day combination.

The fixes all remove the ambiguity before the user starts the report: separate [semantic layers](semantic-layer-minimal-design.md) per star so each layer exposes only one join path, or heavy use of per-star views and aliases of the shared dimensions within one layer (at the cost of clutter such as ordered-product-name versus shipped-product-name). Comparisons that genuinely span processes — including comparisons involving factless tables, where the naive SQL is a slow set operation or subquery — belong in a prebuilt [consolidated fact table](consolidated-fact-table.md) that pins down one comparison flavor per table, leaving hand-written SQL to experts for the ad-hoc remainder.
