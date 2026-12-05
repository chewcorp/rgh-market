---
type: concept
title: Independent Test Oracles
description: >
  Expected values must be derived independently of the production algorithm or
  a test merely duplicates the same mistake.
sources:
  - title: "Unit Testing Principles, Practices, and Patterns"
    resource: "Khorikov, ch. 11"
---

Do not compute an expected result in the test with the same formula or branches
as the system under test. Such a test embeds the implementation twice and
cannot reliably distinguish a defect from a coordinated edit to both copies.

Hard-code representative results calculated independently, preferably from a
domain expert, trusted reference, or characterized legacy output. This makes
the assertion a real oracle and preserves resistance to refactoring.
