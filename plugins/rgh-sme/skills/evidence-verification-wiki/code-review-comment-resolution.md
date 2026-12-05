---
type: concept
title: Code Review Comment Resolution
description: >
  A review finding is resolved only when its required action or reasoned disposition is explicit and visible before integration.
sources:
  - title: Software Engineering at Google
    resource: "Software Engineering at Google (Winters, Manshreck, Wright, eds.), ch. 9"
  - title: Software Engineering at Google
    resource: "Software Engineering at Google (Winters, Manshreck, Wright, eds.), ch. 21"
---

Review tools should distinguish comments that block integration from
informational suggestions. The author addresses a blocking finding through a
revision or an explanation accepted by the reviewer; a later snapshot alone
does not prove that the concern disappeared.

Require each blocking thread to reach a recorded disposition before commit.
This preserves what was examined and why acceptance changed, supporting the
[precommit review loop](precommit-code-review-loop.md) and preventing unresolved
findings from being mistaken for approval.

A workflow may let authors mark a thread resolved without mandatory reviewer
re-review, but that is an explicit trust choice rather than equivalent evidence.
Hard reviewer approvals and the soft unresolved-comment count should remain
separate signals so later auditors can see what the reviewer personally granted.
