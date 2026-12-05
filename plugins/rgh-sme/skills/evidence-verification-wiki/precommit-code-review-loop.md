---
type: concept
title: Precommit Code Review Loop
description: >
  Precommit review iterates an independently inspected diff and explicit comment resolution before a proposed change enters the shared codebase.
sources:
  - title: Software Engineering at Google
    resource: "Software Engineering at Google (Winters, Manshreck, Wright, eds.), ch. 9"
  - title: Software Engineering at Google
    resource: "Software Engineering at Google (Winters, Manshreck, Wright, eds.), ch. 21"
---

The author uploads a patch and description, performs self-review and automated
checks, and requests review from another engineer. Reviewers inspect the diff,
record findings, and distinguish required changes from informational comments.
The author revises, replies, and uploads new snapshots until findings are
resolved and an independent reviewer grants consent.

The workflow makes both the examined object and its evolution reviewable. It
does not reopen design decisions already settled elsewhere; its verification
claim is that the proposed implementation is understandable, appropriate, and
does what the author says. Smaller changes improve this loop through the
[review batch-size effect](review-batch-size-effect.md).

Each upload is a distinct snapshot. Review state attached to a modified file
must be invalidated when a later snapshot changes that file, while unchanged
files can retain their status. Reviewers need to compare any two snapshots so
that re-review verifies the delta rather than relying on memory of the previous
version.
