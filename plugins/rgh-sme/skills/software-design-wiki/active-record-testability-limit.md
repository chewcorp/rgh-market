---
type: concept
title: Active Record Testability Limit
description: >
  A domain object that loads, persists, and notifies for itself combines
  business decisions with out-of-process collaborators and becomes costly to test.
sources:
  - title: "Unit Testing Principles, Practices, and Patterns"
    resource: "Khorikov, ch. 7"
---

Active Record can suit a small, short-lived application, but it scales poorly
when domain behavior grows. Database and message-bus calls make business rules
depend on external state, placing important branching and many collaborators in
the same class. Adding interfaces changes the mechanics of access without
removing the collaborators.

Move I/O into an [application service](application-service-orchestration-only.md),
reconstruct domain objects before invoking behavior, and persist their resulting
state afterward. This restores
[complexity-collaborator separation](complexity-collaborator-separation.md).
