---
type: concept
title: Three-Level Dimensional Documentation
description: >
  A documentation architecture for analytical data models structured into business requirements, top-level architectural design, and detailed technical specifications, separating analytical intent from implementation contracts.
sources:
  - title: "Star Schema: The Complete Reference"
    resource: "Star Schema: The Complete Reference (Christopher Adamson), ch. 18"
---

Documenting a dimensional data architecture succeeds by organizing design artifacts into three progressively detailed levels rather than producing monolithic database specifications:

1. **Requirements documentation** — captures business measurement needs without requiring readers to understand database joins. For each subject area, it records the business process, organizational roles, analytic requirements (expressed as business measurement detail rather than technical grain), and process measurements. Cross-subject-area needs are summarized in a high-level requirements cross-reference matrix that previews cross-functional data sharing.
2. **Top-level design** — describes the logical architecture of stars and dimensions for architecture review sessions. Stars document process grain, fact types (additive, semi-additive, nonadditive), dimension roles, and load frequencies. Dimensions document natural keys, slow-change behaviors, and significant hierarchies. A central [conformance matrix](conformance-matrix.md) maps facts against conformed dimensions to specify drill-across capabilities.
3. **Detailed design** — specifies column-by-column and table-by-table implementation details for ETL developers and report authors. Column specifications define surrogate keys, natural keys, data types, and transformation rules. Table specifications record source system joins, complex multi-source mediation pseudo-code, load processing rules, security access rules, and annual row growth estimates for capacity planning.

This progressive structure parallels the [conceptual, logical, and physical modeling progression](conceptual-logical-physical-modeling-progression.md): requirements documentation records business intent from [elicitation workshops](dimensional-modeling-four-step-elicitation.md), top-level design captures architectural decisions and interfaces, and detailed design provides binding specifications for implementation and QA testing.
