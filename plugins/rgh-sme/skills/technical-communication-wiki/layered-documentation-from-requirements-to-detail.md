---
type: concept
title: Layered Documentation from Requirements to Detail
description: >
  Document a single system design in three progressively detailed layers —
  business requirements, top-level design for review, column-level specs
  for builders — so each reader gets the level they need without wading
  through the others.
sources:
  - title: "Star Schema: The Complete Reference"
    resource: "Star Schema: The Complete Reference (Christopher Adamson), ch. 18"
---

One design, three documents, each for a different reader and a different job:

1. **Requirements** — what the business needs measured or built, stated in business terms with no implementation concepts (no tables, columns, or joins). This layer must be legible to readers who will never read further, so frame it around familiar processes and the roles each stakeholder group plays in them; see [translating technical material for general readers](translating-technical-material-for-general-readers.md). Requirements that span multiple areas get listed separately with their own cross-reference matrix, since they belong to no single section.
2. **Top-level design** — a technical and functional description of each major piece, and the focal point of design review sessions. Each entry states what the piece is, what type of thing it is, its granularity, its components, and usage notes on special patterns — accompanied by diagrams that show only key fields plus attributes of significance, not every column (see [using visuals effectively](using-visuals-effectively.md)). When cross-linkage between pieces matters, carry it in a [coverage matrix](replacing-unreadable-diagrams-with-coverage-matrices.md) rather than a diagram.
3. **Detailed design** — column-by-column (or field-by-field) specifications backing the top level, normally tabular: name, type, size, definition in business language, example data, source elements, and transformation rules. Table-level concerns that don't fit at column level — source relationships, processing rules, security requirements, load cadence, capacity planning — go in a separate per-table section rather than bloating every row.

Two process rules keep the layers honest. First, **stabilize the high level before detailing**: design work stays fluid while requirements are still being gathered, and moving to full column-level detail is only advisable once the high-level design has settled — detailing an unstable structure manufactures rework. Second, **don't gate reviews on full detail**: detailed specs need not be finished to run design reviews, but must be complete by project end — reviewers work from the top level, builders and testers from the detail. Detail work itself can be delegated by expertise (naming standards, definitions, source mappings to whoever owns each), since the layer structure tells each contributor exactly which piece is theirs.

This is the document-structure analog of [choosing documentation types](choosing-documentation-types.md) and [matching structure to reader patience](matching-document-structure-to-reader-patience.md): the underlying content is fixed, but its delivery is layered so a business stakeholder, a reviewer, and a builder each meet the same design at the depth their job requires.
