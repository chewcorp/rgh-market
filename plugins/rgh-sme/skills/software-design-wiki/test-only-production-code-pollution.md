---
type: concept
title: Test-Only Production Code Pollution
description: >
  Production branches and switches used only by tests increase maintenance and
  risk accidentally activating test behavior in release code.
sources:
  - title: "Unit Testing Principles, Practices, and Patterns"
    resource: "Khorikov, ch. 11"
---

A boolean such as `isTestEnvironment` that disables real behavior mixes test
mechanics into the production path. It enlarges the release code, introduces a
branch that can be selected accidentally, and obscures which behavior is part
of the real contract.

Move the variation behind a genuine dependency boundary and provide a
[fake](fake-objects.md) to the test. An interface introduced only for testing
still has a cost, but it contains no executable test branch and is safer than
conditional production behavior.
