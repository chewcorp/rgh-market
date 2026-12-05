---
type: concept
title: Intention-Implementation Consistency Check
description: >
  Verifying that code behavior semantically matches the developer's documented
  intent catches hidden logic errors and misleading comments that
  code-only inspection misses.
sources:
  - title: "LLM-Based Agentic Systems for Software Engineering: Challenges and Opportunities"
    resource: "LLM-Based Agentic Systems for Software Engineering: Challenges and Opportunities (Tang, Runkler), sec. 3.3"
---

# Intention-Implementation Consistency Check

Code that is internally consistent can still be wrong — it faithfully
implements something nobody intended. An intention-implementation check closes
that gap in two stages:

1. **Incubate the intent context**: gather dependencies, comments, and commit
   context around the change to establish what the developer stated or implied
   the code should do.
2. **Check semantic alignment** between that stated intent and the actual code
   logic, flagging divergences as hidden logic errors — or as misleading
   comments, which are themselves defects since the next reader will trust
   them.

This is a correspondence check between two artifacts (words about the code vs.
the code), not a correctness proof of either alone — the same move as asking
"does this cited source actually support this claim?" in
[source grounded claims simplify verification](source-grounded-claims-simplify-verification.md).
Either side can be the faulty one: the code may betray correct intent, or the
intent record may misdescribe correct code. Report which direction the finding
points, so the fix lands on the right artifact.
