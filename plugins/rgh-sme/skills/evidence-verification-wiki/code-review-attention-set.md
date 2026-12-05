---
type: concept
title: Code Review Attention Set
description: >
  An attention set explicitly identifies whose action currently blocks a review, reducing latency and ambiguity in an iterative author-reviewer exchange.
sources:
  - title: Software Engineering at Google
    resource: "Software Engineering at Google (Winters, Manshreck, Wright, eds.), ch. 21"
---

Code review is turn-based: after comments, the author must revise or reply; after
a revision, reviewers must reassess. Without explicit state, each party may
assume the other owns the next action and the change stalls.

Update the attention set automatically when comments are published or a new
snapshot arrives, with manual override for exceptions. Surface it in dashboards
and notifications so coordination remains part of the review record rather than
an untraceable side conversation.
