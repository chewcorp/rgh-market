---
type: concept
title: Minimise Duplicate Code Reviewers
description: >
  Additional reviewers have diminishing verification value when they repeat the same scrutiny, while each adds coordination and latency cost.
sources:
  - title: Software Engineering at Google
    resource: "Software Engineering at Google (Winters, Manshreck, Wright, eds.), ch. 9"
---

One accountable primary reviewer often supplies most of the independent
comprehension value for a small change. Adding reviewers in pursuit of unanimous
consent can diffuse responsibility and delay integration without proportionate
new evidence.

When multiple reviewers are justified, assign distinct scopes—such as
correctness, ownership, security, or language practice—rather than asking each
to duplicate the whole pass. Preserve those scopes through
[separate approval roles](separate-code-review-approval-roles.md).
