---
type: concept
title: Mini-Dimension Browsing Aliases
description: Exposing current-value and as-was views of a mini-dimension separately so BI browse queries cannot mix the two join paths.
sources:
  - title: "Star Schema: The Complete Reference"
    resource: "Star Schema: The Complete Reference (Christopher Adamson), ch. 16"
---

A [slowly changing dimension type 4](slowly-changing-dimension-type-4.md) mini-dimension connects to its base dimension two ways: a direct current-key shortcut for browsing, and an indirect path through the [fact table](fact-table.md) preserving values as of each transaction. A SQL generator sees both join paths and can pick the wrong one — bringing the shortcut join into a fact query silently substitutes current coverage values for historic ones.

Configure two aliases of the mini-dimension in the [semantic layer](semantic-layer-minimal-design.md) or views: one joined to the base dimension for browsing (named e.g. current-family-size, representing today's values only) and one joined to the fact table for measurement queries (e.g. historic-family-size, representing values as of the transaction). This supports browsing current mini-dimension values against the base dimension; tracking how the historic correlation itself evolved needs a [factless fact table](factless-fact-table.md) recording the history, since the shortcut join carries no history by design.
