---
type: concept
title: Test Scope-Feedback Tradeoff
description: >
  Broader tests protect more integrated behavior but return slower feedback,
  while narrower tests trade breadth for speed.
sources:
  - title: "Unit Testing Principles, Practices, and Patterns"
    resource: "Khorikov, ch. 4"
---

No test maximizes regression protection, resistance to refactoring, and fast
feedback simultaneously. End-to-end tests execute the most production and
third-party code but are slow; focused tests run frequently but exercise less
of the integrated system.

Keep resistance to refactoring non-negotiable by asserting behavior rather than
implementation. Then choose scope according to the risk: use fast tests for
important domain decisions and a smaller number of broader tests for dependency
assumptions and integration paths.
