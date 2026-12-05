---
type: concept
title: API Referenced Data Representation
description: >
  When records reference other records, the API must document whether
  related data is embedded in the message or linked for separate retrieval
  — a trade-off between call count, message size, freshness, and privacy.
sources:
  - title: Patterns for API Design
    resource: "Patterns for API Design (Zimmermann, Stocker, Lübke, Zdun, Pautasso), ch. 3"
---

Referenced data in API messages can be represented two ways, and the
choice affects granularity, coupling, and freshness:

- **Embedded entity** — target-end data is included inside the source
  representation, avoiding multiple round trips when clients always need
  related records together.
- **Linked information holder** — a link element points to another
  endpoint; optionally via a [link lookup
  resource](api-information-holder-data-roles.md) for indirection. Keeps
  messages small; links resolve to current data rather than stale copies.

The two conflict on performance dimensions: minimizing message size versus
minimizing call count. Embedded data can go stale once stored; links stay
fresh but increase chattiness. Privacy also matters — source and target
records may have different protection needs (a person versus payment
details), arguing against blind embedding.

Combinations are valid (embedded aggregate with linked sub-records). Record
which relationships use which representation, the client tasks that justify
it, and accepted costs (unused embedded fields transferred, or extra calls
for linked content). This decision belongs in [architectural decision
capture](architectural-decision-capture.md) alongside [API design trade-off
dimensions](api-design-trade-off-dimensions.md) for data currency.
