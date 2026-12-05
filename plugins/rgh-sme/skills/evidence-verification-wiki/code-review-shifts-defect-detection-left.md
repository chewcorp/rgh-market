---
type: concept
title: Code Review Shifts Defect Detection Left
description: >
  Precommit peer review moves defect discovery to a cheaper point before integration, deployment, and downstream dependence amplify correction cost.
sources:
  - title: Software Engineering at Google
    resource: "Software Engineering at Google (Winters, Manshreck, Wright, eds.), ch. 9"
---

An independent reviewer can catch bugs, missing tests, inefficiency, and
unsupported implementation claims while the author still has context and the
change remains isolated. The benefit depends on a lightweight workflow; a
heavyweight gate that cannot scale invites bypass and may cost more than its
early detection saves.

Combine human judgment with [automation before review](automation-before-human-code-review.md)
and keep the [review unit small](review-batch-size-effect.md). Approval should
prefer a genuine improvement over holding integration for a subjective ideal.
