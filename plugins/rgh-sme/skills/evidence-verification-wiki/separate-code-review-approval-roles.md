---
type: concept
title: Separate Code Review Approval Roles
description: >
  Correctness consent, code ownership, and language-practice approval are distinct verification claims that may be granted by different qualified reviewers.
sources:
  - title: Software Engineering at Google
    resource: "Software Engineering at Google (Winters, Manshreck, Wright, eds.), ch. 9"
---

An independent LGTM checks that a change is understandable, appropriate, and
does what it claims. Owner approval checks whether it belongs in that part of
the codebase and can be maintained there. Language-readability approval checks
conformance to shared language practice. One person may hold all competencies,
but one generic “approved” bit hides which claims were actually examined.

Represent approvals separately and record who supplied each. This lets
reviewers specialise, makes missing authority visible, and creates an
[audit trail](verification-accounting.md) that distinguishes peer examination
from stewardship and credentialed practice review.
