---
type: concept
title: Automation Before Human Code Review
description: >
  Fast deterministic analyzers and presubmit checks should expose machine-detectable failures before scarce human review attention is spent.
sources:
  - title: Software Engineering at Google
    resource: "Software Engineering at Google (Winters, Manshreck, Wright, eds.), ch. 21"
  - title: Software Engineering at Google
    resource: "Software Engineering at Google (Winters, Manshreck, Wright, eds.), ch. 9"
---

Run lightweight analysis when a snapshot is uploaded and resource-intensive
tests when review is requested or commit is attempted. Present findings inline
but distinguish them visually and semantically from human comments. A reviewer
can convert an automated finding into a blocking human concern when judgment is
needed.

Automation supplies repeatable evidence and catches routine defects; it does
not grant the independent comprehension or appropriateness judgment represented
by LGTM. Keeping those signals separate prevents
[automation bias](automation-bias-in-verification.md) and preserves the human
claim in [separate approval roles](separate-code-review-approval-roles.md).
