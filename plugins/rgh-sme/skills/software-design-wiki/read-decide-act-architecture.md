---
type: concept
title: Read-Decide-Act Architecture
description: >
  Read external state at the boundary, decide entirely in memory, then apply
  resulting writes after the business operation completes.
sources:
  - title: "Unit Testing Principles, Practices, and Patterns"
    resource: "Khorikov, ch. 7"
---

Structure a use case into three phases: read the required data, run business
decisions over in-memory objects, then apply database writes and external
messages. The middle phase becomes fast and deterministic, while the outer
phases remain thin orchestration.

Conditional reads create a tradeoff. Reading everything up front preserves a
simple controller but can waste I/O; allowing domain logic to fetch data harms
testability. Prefer splitting decisions into steps with guarded domain
operations, accepting limited controller complexity when performance requires
it.
