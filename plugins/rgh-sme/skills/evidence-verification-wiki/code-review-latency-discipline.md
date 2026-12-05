---
type: concept
title: Code Review Latency Discipline
description: >
  Reviewers should respond promptly or acknowledge delay because waiting time is part of the verification workflow's cost and can drive bypass or oversized queues.
sources:
  - title: Software Engineering at Google
    resource: "Software Engineering at Google (Winters, Manshreck, Wright, eds.), ch. 9"
---

A useful service expectation is initial feedback within one working day, not
necessarily complete resolution. If a full pass is impossible, acknowledge the
request and reset expectations. Avoid piecemeal review that reveals unrelated
findings only after each previous round is addressed; inspect the complete
change and publish a coherent pass.

Track whose turn it is through an [attention set](code-review-attention-set.md).
Low latency preserves the value of independent review by reducing pressure to
skip it and keeping the author's context fresh.
