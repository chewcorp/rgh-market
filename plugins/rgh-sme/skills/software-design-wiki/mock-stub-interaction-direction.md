---
type: concept
title: Mock and Stub Interaction Direction
description: >
  Mocks examine outgoing side-effect commands while stubs provide incoming
  query data without being verified.
sources:
  - title: "Unit Testing Principles, Practices, and Patterns"
    resource: "Khorikov, ch. 5"
---

A mock substitutes a command the system sends outward to change collaborator
state and records whether that effect was requested. A stub substitutes a query
that brings data into the system. The same framework object can play either role
depending on whether the test configures a return or verifies a call.

The distinction follows [command/query separation](command-query-separation.md),
not the library class name. A double can stub one method and mock another; judge
each interaction independently.
