---
type: concept
title: Greenfield Review Verifies Design Conformance
description: >
  Review of new code should verify that implementation conforms to the previously approved design rather than using the diff to redo architecture decisions.
sources:
  - title: Software Engineering at Google
    resource: "Software Engineering at Google (Winters, Manshreck, Wright, eds.), ch. 9"
---

New projects should not first become visible as a large implementation diff.
Once design, APIs, and need have been reviewed separately, code review checks
that the implementation matches those commitments, has ownership and tests,
and remains understandable as assumptions change.

If the implementation exposes a genuine flaw in the design, route that finding
back to the appropriate design process rather than silently changing scope.
This preserves a clear verification claim in
[code-review scope](code-review-scope-follows-change-type.md).
