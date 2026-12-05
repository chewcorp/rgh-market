---
type: concept
title: Code Review Scope Follows Change Type
description: >
  Review questions should be selected from the proposed change's evidence needs rather than applying one undifferentiated checklist to every diff.
sources:
  - title: Software Engineering at Google
    resource: "Software Engineering at Google (Winters, Manshreck, Wright, eds.), ch. 9"
---

Greenfield code must match an agreed design and establish ownership, tests, and
maintenance context. Behaviour changes need evidence that contracts and tests
move together. Optimisations need comparable benchmark evidence. Bug fixes need
a regression oracle. Rollbacks need proof that reverting remains safe, and
generated large-scale changes need local applicability review.

Record the change type and expected evidence in the
[change description](change-description-as-review-evidence.md). This makes
scope explicit and keeps code review focused on verifying the implementation
rather than reopening a design decision that belongs to an earlier review.
