---
type: concept
title: System-Edge Interaction Verification
description: >
  Verify an unmanaged side effect at the last application-owned boundary before
  it leaves the process.
sources:
  - title: "Unit Testing Principles, Practices, and Patterns"
    resource: "Khorikov, ch. 9"
---

Mocking an intermediate dispatcher or domain-specific wrapper skips the code
that translates intent into the externally visible protocol and couples the
test to an internal class. Place the double at the final adapter and assert on
the actual message or command external consumers depend on.

This executes more production translation code while remaining resistant to
internal refactoring. Calibrate precision to the external contract: a message-
bus schema may need exact verification, while human-oriented log wording may
only require relevant content.
