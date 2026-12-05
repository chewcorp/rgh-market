---
type: concept
title: Knowledge-Base Verification Lint
description: >
  A recurring lint pass searches a derived knowledge base for contradictions, stale claims, missing provenance, and evidence gaps that retrieval alone will not expose.
sources:
  - title: LLM Wiki
    resource: "LLM Wiki (author not stated), Architecture; Operations"
---

Verification is a continuing maintenance operation. Compare claims that describe
the same reality, identify newer evidence that supersedes older conclusions,
find citations that no longer support current wording, and flag important
claims with no traceable source. Missing perspectives and data gaps should
become explicit research tasks.

Run lint periodically and after ingestion that changes established conclusions.
It complements [stale-evidence maintenance](stale-evidence-maintenance.md) and
[cross-statement consistency checks](cross-statement-consistency-check.md),
while the separation of [raw sources from derived claims](immutable-sources-separate-from-derived-claims.md)
provides the oracle for repair.
