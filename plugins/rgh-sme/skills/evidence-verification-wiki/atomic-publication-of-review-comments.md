---
type: concept
title: Atomic Publication of Review Comments
description: >
  Reviewers should inspect the whole change before publishing a coherent batch of findings, rather than exposing partial reactions as they read.
sources:
  - title: Software Engineering at Google
    resource: "Software Engineering at Google (Winters, Manshreck, Wright, eds.), ch. 21"
---

Drafting comments incrementally preserves locality, but publishing them only
after reviewing the complete change lets the reviewer revise early reactions in
light of later context, remove duplicates, and distinguish systemic findings
from misunderstandings resolved elsewhere in the diff.

The batch becomes a coherent review pass while individual comments remain tied
to exact lines and resolution state. This supports
[comment resolution](code-review-comment-resolution.md) without sacrificing the
reviewer's ability to form a whole-change judgment.
