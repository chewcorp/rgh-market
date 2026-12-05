---
type: concept
title: Layered Review for Generated Large-Scale Changes
description: >
  Large generated changes scale review by separating prior verification of the transformation from local verification of its applicability.
sources:
  - title: Software Engineering at Google
    resource: "Software Engineering at Google (Winters, Manshreck, Wright, eds.), ch. 9"
---

An oversight group reviews the transformation tool, method, and global safety
case. Local owners then inspect whether the generated change is correct for
their code and report local exceptions. Asking every local reviewer to relitigate
the shared method duplicates effort and makes organisation-wide migration
impossible.

Route method-level objections back to the oversight layer while preserving
local findings in each change record. This is not reduced scrutiny; it assigns
distinct claims to reviewers positioned to verify them, like
[separate approval roles](separate-code-review-approval-roles.md).
