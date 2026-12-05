---
type: concept
title: Code Review as Contextual Knowledge Transfer
description: >
  Code review transfers expertise at the moment it can be applied to a concrete proposed change, making learning timely and traceable.
sources:
  - title: Software Engineering at Google
    resource: "Software Engineering at Google (Winters, Manshreck, Wright, eds.), ch. 9"
---

Authors seek reviewers with relevant code or domain knowledge; reviewers can
offer techniques and informational comments while learning from the author's
work in return. Because the exchange is attached to an active diff, advice has
immediate context and an observable disposition rather than becoming generic
training detached from use.

Keep informational comments distinct from blocking findings, and preserve them
in the [review history](code-review-history-as-verification-record.md). This is
the review workflow's concrete contribution to knowledge flow, not a substitute
for its independent verification claim.
