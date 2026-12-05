---
type: concept
title: Bug Fix Requires a Regression Oracle
description: >
  A bug-fix review should require a test that reproduces the original failure and distinguishes the corrected behaviour from the broken one.
sources:
  - title: Software Engineering at Google
    resource: "Software Engineering at Google (Winters, Manshreck, Wright, eds.), ch. 9"
---

The bug reveals an untested assumption or inadequate oracle. Add a test that
fails against the originating defect and passes with the fix, so the change's
claim is independently executable and future recurrence is detectable.

Keep unrelated improvements out of the fix. Narrow scope simplifies review,
regression testing, and rollback, and makes the causal relation between change
and corrected behaviour more checkable. This is a specific application of
[verification oracles](verification-oracles.md).
