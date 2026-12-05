---
type: concept
title: Code Comprehension as Review Evidence
description: >
  An independent reviewer's inability to understand a change is evidence that the implementation or its explanation is not yet maintainable enough to approve.
sources:
  - title: Software Engineering at Google
    resource: "Software Engineering at Google (Winters, Manshreck, Wright, eds.), ch. 9"
---

Review is often the first time someone other than the author constructs a mental
model of the change. Because the author carries unstated context, their own
understanding cannot verify that future maintainers will understand it. Choose a
reviewer with the perspective of likely users or maintainers where possible.

Treat comprehension questions as valid findings even when the code is
functionally correct. The remedy may be clearer structure, naming, comments, or
a better [change description](change-description-as-review-evidence.md), not
necessarily a logic change. LGTM should represent both plausibility of
correctness and independent comprehension.
