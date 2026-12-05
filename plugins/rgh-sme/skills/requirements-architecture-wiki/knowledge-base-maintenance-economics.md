---
type: concept
title: Knowledge Base Maintenance Economics
description: >
  Knowledge bases are often abandoned because the bookkeeping cost of maintaining consistency and cross-references grows faster than the perceived value.
sources:
  - title: LLM Wiki
    resource: "LLM Wiki, Why this works; Note"
---

The primary reason teams abandon knowledge bases is not the effort of reading or thinking, but the cumulative burden of **bookkeeping**—updating cross-references, revising summaries, recording conflicts with new evidence, and preserving consistency across multiple pages.

As the size of a knowledge base grows:
1.  **Maintenance Cost Escalates:** The work to integrate a single new piece of information increases exponentially, as it may touch and require updates to 10–15 existing pages.
2.  **Fatigue Leads to Decay:** Human curators, suffering from fatigue and boredom, resist making widespread minor updates.
3.  **Perceived Value Drops:** The presence of outdated, contradictory, or orphaned pages causes users to lose trust in the knowledge base, leading to abandonment.

Treating [maintenance as an explicit first-class operation](ingest-query-lint-loop.md) and delegating bookkeeping to an LLM reduces this maintenance cost toward zero, maintaining the viability of the knowledge base.
