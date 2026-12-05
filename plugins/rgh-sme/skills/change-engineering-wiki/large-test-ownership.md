---
type: concept
title: Large Test Ownership
description: >
  Integration and feature-spanning tests need documented owners with both
  ability and incentive to maintain them — without ownership, failures
  linger and the test rots.
sources:
  - title: "Software Engineering at Google"
    resource: "Software Engineering at Google (Winters, Manshreck, Wright), ch. 16"
---

# Large Test Ownership

A unit test is owned by the team owning the unit. **Large tests** span
multiple units and services, so ownership is ambiguous — without clear
owners, contributors can't safely change the test, failures take longer to
resolve, and **the test rots**.

Ownership models:

- **Project integration tests** — owned by the project lead.
- **Feature-focused tests** spanning services for one business scenario —
  owned by a feature owner (end-to-end engineer, product manager, or test
  engineer) who owns the business-scenario description and has incentive to
  keep the test healthy.

Automation aids:

- **Code ownership** — standalone test artifacts use the same OWNERS
  mechanism as production code.
- **Per-test annotations** — when multiple test methods with different
  feature owners share a class, structured per-method owner metadata routes
  failures to the right contact.

Ownership pairs with [known failure suppression in
CI](known-failure-suppression-in-ci.md) and [CI as
alerting](ci-as-alerting.md): suppressed or flaky large tests still need
an accountable owner, not an orphaned failure in post-submit.

Larger tests also lack the standardization unit tests enjoy — each system's
architecture drives bespoke infrastructure, so large tests are often skipped
during codebase-wide refactors and are harder to teach. Clear ownership is
the organizational backstop when tooling can't be unified.
