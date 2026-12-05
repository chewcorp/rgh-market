---
type: concept
title: Replacing Unreadable Diagrams with Coverage Matrices
description: >
  When pairwise relationships grow past what a diagram can show legibly,
  replace the diagram with a matrix whose rows and columns enumerate the
  two sides and whose cells mark valid pairings, so any shared column
  directly identifies a legal combination without extra inference.
sources:
  - title: "Star Schema: The Complete Reference"
    resource: "Star Schema: The Complete Reference (Christopher Adamson), ch. 18"
---

A table-relationship diagram becomes unreadable past a handful of nodes — around three fact tables in Adamson's dimensional-design experience — because every additional pairwise connector multiplies the lines a reader must trace. The fix is to stop drawing the relationships and instead build a matrix: rows enumerate one side (e.g. fact tables), columns enumerate the other (e.g. dimension tables), and a checkmark in a cell records that the pairing is valid. Any shared checkmark column then directly identifies a legal combination without extra inference, which is the whole point — the reader scans a column instead of tracing lines.

Two details make the matrix trustworthy rather than merely compact. First, record inherited membership explicitly: if a row's own member rolls up to a broader grouping, check the grouping's column too, so the matrix answers the reader's actual question (what can combine) rather than only the narrow membership fact. Second, list only members of cross-cutting significance — entries local to a single row add columns without answering any combination question and can be omitted, with a wider supplementary matrix covering everything only if some readers genuinely need it. For large implementations, pair one enterprise-level matrix with additional per-area matrices rather than forcing one matrix to serve every scale.

The same mechanism works before any implementation exists: a requirements cross-reference matrix with business-friendly rows and major linking columns previews the detailed matrix to come, letting a scan reveal which analyses reach which level of detail. In both forms the matrix earns its place the same way an [exhaustive matrix for conditional logic](exhaustive-matrices-for-unambiguous-logic.md) does — an unconsidered pairing shows up as a visibly empty cell rather than a silent gap — applied here to coverage across two dimensions instead of combinations of conditions.
