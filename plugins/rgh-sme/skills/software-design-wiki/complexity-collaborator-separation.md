---
type: concept
title: Complexity-Collaborator Separation
description: >
  Code should be deep in decisions or wide in collaborators, but not both, so
  important logic remains inexpensive to test.
sources:
  - title: "Unit Testing Principles, Practices, and Patterns"
    resource: "Khorikov, ch. 7"
---

Complex or domain-significant code provides high regression-protection value;
many mutable or out-of-process collaborators make tests expensive to arrange
and brittle to verify. Combining both properties creates overcomplicated code
that is too risky to leave untested and too costly to test well.

Separate deep decisions from wide orchestration. Move business rules and
algorithms into collaborator-light modules and leave integration mechanics in
a [humble object](humble-object-pattern.md). The more important a rule is, the
fewer collaborators its implementation should require.
