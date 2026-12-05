---
type: concept
title: Rate-Limit Contract
description: >
  Publish how many requests a client may make in a time window and the response
  returned when that allowance is exhausted.
sources:
  - title: "Patterns for API Design"
    resource: "Zimmermann et al., ch. 9"
---

Define the client identity, scope, quota, reset window, and whether the window is
fixed or rolling. On exhaustion, return a stable error such as HTTP 429 and state
whether requests are rejected, delayed, or served best-effort.

Tune limits from observed cost and abuse risk. Limits that are too high provide
no protection; limits that are too low turn ordinary client behavior into a
reliability problem.
