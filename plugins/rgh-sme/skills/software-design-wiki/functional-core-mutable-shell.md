---
type: concept
title: Functional Core, Mutable Shell
description: >
  Keep decisions in a pure immutable core and convert their returned values
  into external effects in a thin mutable shell.
sources:
  - title: "Unit Testing Principles, Practices, and Patterns"
    resource: "Khorikov, ch. 6"
---

The shell gathers external inputs, invokes a [pure decision](pure-function-contract.md),
and applies the returned instructions as database writes, messages, or file
changes. Decision values must contain enough information for the shell to act
without making additional business choices.

This is a strict form of [read-decide-act architecture](read-decide-act-architecture.md).
Test the core extensively with output assertions and cover the branchless shell
with a smaller set of integration tests. Unlike ordinary hexagonal architecture,
the core avoids even in-memory mutation.
