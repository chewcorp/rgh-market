---
type: concept
title: Code Review History as Verification Record
description: >
  Preserving snapshots, findings, replies, and approvals makes a review independently auditable and explains why the code reached its committed form.
sources:
  - title: Software Engineering at Google
    resource: "Software Engineering at Google (Winters, Manshreck, Wright, eds.), ch. 21"
  - title: Software Engineering at Google
    resource: "Software Engineering at Google (Winters, Manshreck, Wright, eds.), ch. 9"
---

The final diff alone cannot show which risks were noticed, which alternatives
were rejected, or whether a later line exists because of a review finding.
Retain every snapshot, comparisons between them, published comments and their
dispositions, reviewer identities, approval roles, analyzer results, and
post-commit context.

The record supports code archaeology, audit, and later debugging without turning
inline code comments into a history log. It is a concrete application of
[verification accounting](verification-accounting.md) to the change lifecycle.
