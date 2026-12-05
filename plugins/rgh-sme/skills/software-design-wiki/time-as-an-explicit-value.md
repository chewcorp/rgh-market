---
type: concept
title: Time as an Explicit Value
description: >
  Capture the clock once at an operation boundary and pass the resulting time
  value through business logic for deterministic tests.
sources:
  - title: "Unit Testing Principles, Practices, and Patterns"
    resource: "Khorikov, ch. 11"
---

Reading ambient static time inside domain logic creates hidden input and makes
tests share mutable clock configuration. Instead, inject a clock service at the
outer orchestration boundary, read it once, and pass the plain time value into
the business operation.

Values are simpler to construct and compare than service doubles, and a single
captured instant avoids act/assert races. Reserve the clock interface for the
edge that actually queries time; keep the domain dependent on an immutable
value.
