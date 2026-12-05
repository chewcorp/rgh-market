---
type: concept
title: Conformance Matrix
description: >
  A matrix mapping fact tables against shared conformed dimension tables and rollups that documents enterprise integration points and valid drill-across combinations without unreadable entity-relationship diagrams.
sources:
  - title: "Star Schema: The Complete Reference"
    resource: "Star Schema: The Complete Reference (Christopher Adamson), ch. 18"
---

In analytical data architecture, traditional entity-relationship diagrams become unreadable once an enterprise model spans more than three fact tables due to crisscrossing dimensional relationships. A **conformance matrix** (often called an enterprise data warehouse bus matrix) replaces complex diagrams with a concise grid: rows represent business processes or fact tables, and columns represent shared dimension tables and conformed rollups.

Checkmarks indicate which dimensions each fact table can utilize. To make integration unambiguous, checkmarks are placed not only under base dimensions but also under the conformed rollups to which a fact table's dimension rolls up (for example, checking both `salesrep` and its rollups `region` and `territory`). Any shared checked column directly identifies a valid drill-across pairing: an analyst or BI tool can combine metrics across disparate business processes (such as comparing demand forecasts with actual shipments) because the two processes share a common dimensional grain at that rollup.

The matrix serves multiple architectural functions:
- **Integration specification** — defines the shared semantics and natural keys that must be standardized across disparate source systems.
- **Incremental delivery roadmap** — allows development teams to build separate star schemas iteratively while preserving enterprise-wide consistency.
- **Cross-process discovery** — surfaces opportunities where departmental data can enrich decisions in other business areas.

The conformance matrix forms the core of [top-level dimensional architecture documentation](three-level-dimensional-documentation.md) and bridges [business measurement requirements](dimensional-modeling-four-step-elicitation.md) to physical schema implementation.
