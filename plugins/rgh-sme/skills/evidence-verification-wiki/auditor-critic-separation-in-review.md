---
type: concept
title: Auditor-Critic Separation in Review
description: >
  Splitting finding generation from finding validation — one party hypothesizes
  defects with reasoning paths, an independent critic scores them against strict
  criteria — suppresses false positives that single-pass review accepts.
sources:
  - title: "LLM-Based Agentic Systems for Software Engineering: Challenges and Opportunities"
    resource: "LLM-Based Agentic Systems for Software Engineering: Challenges and Opportunities (Tang, Runkler), sec. 3.3"
---

# Auditor-Critic Separation in Review

A single reviewer who both hunts for defects and judges their own findings
over-counts: every hypothesis feels supported by the reasoning that produced
it. Splitting the roles breaks the loop:

- **Auditors** independently scan the artifact, hypothesize candidate defects,
  and record the full reasoning path behind each one.
- **Critics** take those reports — not the artifact alone — and validate and
  score each finding against strict detection criteria, discarding what does
  not meet the bar.

The smart-contract auditing framework GPTLENS instantiates exactly this split
and its value is almost entirely false-positive elimination: auditors are
tuned for recall (hypothesize freely, even randomly), critics for precision.
Multi-role consensus variants reach the same end by a different route —
developer and tester personas reviewing from competing angles until multi-turn
discussion converges.

The pattern generalizes beyond security review. Any verification step where
one party's enthusiasm inflates findings benefits from an independent second
pass that is rewarded only for correct rejections — the structural counterpart
of [blinding to prevent bias](blinding-to-prevent-bias.md), applied to the
reviewer's own output rather than the evidence. Where the first pass is a
mechanical tool rather than a reviewer, the same split appears as contextual
adjudication of ambiguous tool warnings — see
[automated checks before human review](automated-checks-before-human-review.md).
