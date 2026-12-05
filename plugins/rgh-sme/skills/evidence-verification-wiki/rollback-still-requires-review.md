---
type: concept
title: Rollback Still Requires Review
description: >
  Reverting to a previously known state is a new change whose present downstream effects must still be independently examined.
sources:
  - title: Software Engineering at Google
    resource: "Software Engineering at Google (Winters, Manshreck, Wright, eds.), ch. 9"
---

A rollback is quick to generate but the codebase may have changed since the
original commit, and downstream users may already depend on the behaviour being
removed. “It restores old code” is therefore not sufficient evidence that the
current transition is safe.

Review the revert diff, current dependencies, and restoration claim. Small,
atomic original changes lower this verification burden because they can be
undone without entangling unrelated behaviour.
