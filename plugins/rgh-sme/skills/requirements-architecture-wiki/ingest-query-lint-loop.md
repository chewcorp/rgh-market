---
type: concept
title: Ingest-Query-Lint Loop
description: >
  A continuous operational loop for maintaining, querying, and verifying LLM-managed knowledge bases.
sources:
  - title: LLM Wiki
    resource: "LLM Wiki, Architecture; Operations"
---

The ingest-query-lint loop is the primary operational flow of a [three-layer wiki architecture](three-layer-wiki-architecture.md), ensuring knowledge is captured, retrieved, and kept consistent.

*   **Ingest:** The process of adding a new source to the raw collection. The LLM reads the source, summarizes key takeaways, and updates all affected concept pages (often 10–15 pages). This step is ideally done one source at a time with human-in-the-loop review to guide emphasis, with the chosen workflows recorded in the schema.
*   **Query:** The process of searching and reading relevant wiki pages, synthesizing answers, and filing valuable findings or newly discovered connections back into the wiki. This compounds knowledge over time, turning exploratory questions into durable documentation.
*   **Lint:** A periodic, explicit health-check of the wiki to identify contradictions, stale claims, orphan pages, missing cross-references, or data gaps. Maintenance is treated as a first-class, scheduled operation rather than an assumed byproduct of retrieval.

Maintaining the wiki through this loop addresses the core challenge of [knowledge base maintenance economics](knowledge-base-maintenance-economics.md) by automating routine bookkeeping.
