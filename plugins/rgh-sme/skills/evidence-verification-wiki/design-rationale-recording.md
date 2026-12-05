---
type: concept
title: Design Rationale Recording
description: >
  Capturing each design decision with its rationale, assumptions, discarded
  alternatives, and supporting evidence at decision time makes the design
  analyzable and maintainable by later reviewers.
sources:
  - title: "Software Architecture in Practice, 4th Edition"
    resource: "Software Architecture in Practice, 4th Edition (Bass, Clements, Kazman), ch. 22"
---

# Design Rationale Recording

A finished diagram shows the *result* of a thought process, not the reasoning
that produced it. Without the reasoning, a later reviewer cannot tell whether
a decision was sound, which risks were accepted, or which alternatives were
already considered and rejected — so every discarded option gets re-litigated
and every accepted risk gets rediscovered by accident.

Record, per decision, at minimum the **decision and its location** paired with
**rationale and assumptions, including discarded alternatives**. A richer
record adds: what evidence justified the decision, who did what, why shortcuts
were taken, why tradeoffs were made, and what was assumed. Decisions tied to
important quality-attribute satisfaction deserve the most careful recording,
since most design decisions are "good enough" rather than provably optimal —
their risks must be logged for later revisiting.

Two discipline rules make the record trustworthy:

- **Record as made, not afterward.** Memory of why a decision seemed right
  decays within days; reconstruction after the fact rationalizes instead of
  reporting.
- **Scale effort with criticality.** A minimal decision/rationale table for
  routine choices, full evidence-and-tradeoff capture for load-bearing ones —
  review effort follows the same gradient.

The rationale record is what turns a design document from a conclusion into
something an independent reviewer can actually check — the document-structure
half of [review as historical record](review-as-historical-record.md), which
covers the review-thread half. Link decisions to the goals that motivated them
via [decision to requirement traceability](decision-to-requirement-traceability.md).
