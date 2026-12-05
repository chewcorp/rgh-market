---
type: concept
title: Three-Layer Wiki Architecture
description: >
  An architectural pattern that divides an LLM-managed documentation system into raw sources, mutable wiki summaries, and an operational schema.
sources:
  - title: LLM Wiki
    resource: "LLM Wiki, Architecture; Operations"
---

The three-layer wiki architecture organizes an LLM-managed documentation system to separate ownership, mutability, and stability (see [stable vs. volatile documentation](stable-vs-volatile-documentation.md)):

1.  **Raw Sources (Immutable):** The curated, read-only source of truth (e.g., articles, papers, images, data files) that the LLM may read but must never modify.
2.  **The Wiki (LLM-Mutable):** A flat directory of LLM-generated Markdown summaries, concept pages, and cross-references. The LLM owns writes, updates pages as new evidence arrives, maintains consistency, and prevents duplication; humans primarily read this layer.
3.  **The Schema (Co-evolving Rules):** The operational instruction document (e.g., `.claude/agents/...` or `CLAUDE.md` / `AGENTS.md`) defining the structure, conventions, and workflows. This configuration co-evolves with the system to guide LLM behavior consistently across sessions.

This structure allows the LLM to act as a disciplined curator while separating the stable source materials from the evolving synthesis. The lifecycle of this architecture is driven by the [ingest-query-lint loop](ingest-query-lint-loop.md).
