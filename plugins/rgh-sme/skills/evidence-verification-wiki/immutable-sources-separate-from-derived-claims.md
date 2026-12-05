---
type: concept
title: Immutable Sources Separate from Derived Claims
description: >
  Keeping raw evidence read-only and derived synthesis mutable preserves a stable reference against which generated claims can be rechecked.
sources:
  - title: LLM Wiki
    resource: "LLM Wiki (author not stated), Architecture; Operations"
---

Raw papers, articles, images, and datasets form the evidence layer and should
not be rewritten by the agent that interprets them. Generated concept pages and
syntheses may evolve as evidence arrives, but must retain citations back to the
stable originals. Operational instructions remain a third layer that controls
how ingestion and maintenance occur.

This separation prevents a derived summary from silently becoming its own
source and makes later [source-grounded verification](source-grounded-claims-simplify-verification.md)
reproducible. If a raw source must be corrected, preserve provenance and treat
the replacement as an explicit source event rather than an ordinary wiki edit.
