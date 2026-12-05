---
type: concept
title: Change Description as Review Evidence
description: >
  A change description states what changed and why, giving current reviewers and future investigators the context needed to verify the diff.
sources:
  - title: Software Engineering at Google
    resource: "Software Engineering at Google (Winters, Manshreck, Wright, eds.), ch. 9"
---

The summary identifies the change type; the body explains purpose, constraints,
and related modifications. “Bug fix” does not supply a checkable claim about
the intended effect. If review produces a new decision, update the description
or durable code context so the final record matches the accepted change.

The description is part of the [review history](code-review-history-as-verification-record.md),
not disposable request text. It enables later code archaeology to connect a
line to the reason it was introduced and gives the reviewer a claim against
which implementation can be examined.
