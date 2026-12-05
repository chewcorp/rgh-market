---
type: concept
title: Decision to Requirement Traceability
description: >
  Explicitly linking each design decision to the requirement or business goal
  that motivated it lets a reviewer verify coverage instead of trusting
  completeness claims.
sources:
  - title: "Software Architecture in Practice, 4th Edition"
    resource: "Software Architecture in Practice, 4th Edition (Bass, Clements, Kazman), ch. 22"
---

# Decision to Requirement Traceability

A design can be internally coherent and still fail its purpose — it answers
"is my part right?" only through explicit links from each design decision to
the specific requirement or business goal that motivated it. Captured
informally in a table or via tooling, those links let a reviewer check the
claim that matters: every architecturally significant requirement is
*actually satisfied*, not merely acknowledged.

Full coverage of the significant requirements in the trace links is the
assurance mechanism. Gaps are findings, not formatting nits — an important
goal with no linked decision is either unaddressed or addressed by accident,
and neither survives scrutiny. This is the design-time counterpart of mapping
architectural decisions to the quality requirements they support or hinder
during evaluation.

Traceability pairs with [design rationale recording](design-rationale-recording.md):
the trace says *which* goal a decision serves, the rationale says *why* this
decision was judged sufficient for it. A reviewer needs both — coverage
without reasoning is compliance theater, reasoning without coverage is
diligence spent on the wrong goals.
