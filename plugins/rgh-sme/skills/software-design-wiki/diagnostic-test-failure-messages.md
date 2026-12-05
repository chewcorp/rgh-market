---
type: concept
title: Diagnostic Test Failure Messages
description: >
  A failure message should identify the expected result, actual result, and
  relevant inputs without requiring the reader to open the test.
sources:
  - title: "Software Engineering at Google"
    resource: "Winters, Manshreck, and Wright, ch. 14"
---

Prefer assertion APIs that receive the actual subject and can render structured
differences. A bare boolean assertion can report only that `true` was expected;
it cannot show which state, collection member, or parameter was wrong.

Where the framework cannot generate a useful diagnostic, include the operation
inputs, expected value, and actual value explicitly. Fast diagnosis preserves
the value of a failing test and reduces the temptation to delete an obscure
test whose purpose is no longer understood.
