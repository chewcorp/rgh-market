---
type: concept
title: Client Goals Define Observable Behavior
description: >
  An operation or state is observable behavior only when it directly helps a
  particular client achieve a goal.
sources:
  - title: "Unit Testing Principles, Practices, and Patterns"
    resource: "Khorikov, ch. 5"
---

Public visibility and observable behavior are separate dimensions. An operation
or piece of state counts as behavior when it directly helps the relevant client
achieve a goal; otherwise it is an implementation detail even if the language
marks it public. The classification is contextual because a same-codebase
caller, external application, and user interface can have different goals.

Use the client's goal to choose the testing surface. Tests aimed at genuine
behavior resist refactoring, while tests aimed at public implementation details
become [coupled to call mechanics](tests-should-assert-behavior-not-call-mechanics.md).
