---
type: concept
title: Do Not Verify Stub Queries
description: >
  Verifying how a system obtained input from a stub overspecifies an
  implementation detail without checking additional behavior.
sources:
  - title: "Unit Testing Principles, Practices, and Patterns"
    resource: "Khorikov, ch. 5"
---

Once a query return is configured and the resulting behavior asserted, checking
that the query was called once or in a particular order adds no outcome
evidence. It binds the test to the current data-acquisition path and breaks when
an equivalent implementation obtains the input differently.

Reserve interaction verification for externally meaningful commands under
[state-versus-interaction testing](state-testing-over-interaction-testing.md).
Use [purposeful stubbing](purposeful-stubbing.md) only to place the system in the
state required by the assertion.
