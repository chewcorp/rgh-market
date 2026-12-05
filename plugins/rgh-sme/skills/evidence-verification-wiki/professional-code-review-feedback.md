---
type: concept
title: Professional Code Review Feedback
description: >
  Code review feedback should examine the change, seek the author's reasoning, and distinguish required defects from equally valid preferences.
sources:
  - title: Software Engineering at Google
    resource: "Software Engineering at Google (Winters, Manshreck, Wright, eds.), ch. 9"
---

Ask why an approach was chosen before assuming it is wrong. Require change when
the proposal is genuinely deficient, but defer to the author among equally
valid approaches. Keep critique attached to the shared code and future
maintenance burden rather than to the author's competence or identity.

Authors reciprocate by explaining reasoning and addressing every comment,
either through a change or a reasoned disagreement. A disagreement remains open
until both parties have had a chance to respond. This applies
[charitable interpretation](charitable-interpretation-in-review.md) without
weakening the independent check.
