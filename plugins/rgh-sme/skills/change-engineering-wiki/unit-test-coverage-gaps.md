---
type: concept
title: Unit Test Coverage Gaps
description: >
  Larger-scoped tests exist because unit tests structurally cannot verify
  deployment configuration, load behavior, cross-service emergent effects,
  or faithful dependency contracts.
sources:
  - title: "Software Engineering at Google"
    resource: "Software Engineering at Google (Winters, Manshreck, Wright), ch. 16"
---

# Unit Test Coverage Gaps

Unit tests give confidence about individual functions and modules; **large
tests** cover what unit tests cannot — overall system behavior and
automation of manual verification (e.g., compatibility against a new
external API version).

Common gaps:

- **Unfaithful doubles** — mock behavior is defined by the unit author,
  not the dependency owner, so the encoded contract can be wrong; mocks go
  stale when implementation changes without test visibility. Team-provided
  fakes for their own services mostly alleviates this.
- **Configuration** — unit tests cover code inside a binary, not deployment
  configs, starter scripts, or configuration databases. Configuration
  changes are a dominant outage trigger alongside binary pushes — see
  [changes as the dominant outage cause](changes-as-dominant-outage-cause.md).
  Config languages differ from code, roll out faster, and are harder to
  test. Keeping config in version control enables [configuration startup
  presubmit test](configuration-startup-presubmit-test.md) and large-test
  coverage.
- **Load and performance** — unit tests stay small and fast; stress at
  production QPS requires [self-serve staging load
  test](self-serve-staging-load-test.md) or production techniques.
- **Unanticipated inputs and side effects** — unit tests only cover what
  authors imagine; most user-found issues are unanticipated. Spec
  conformance doesn't cover the effective user contract spanning all
  visible behavior.
- **Emergent / vacuum effect** — heavy test-double use narrows scope and
  removes real dependency chaos, missing defect classes entirely.

These gaps justify larger tests in [release verification](release-candidate-regression-testing.md)
while keeping the test pyramid lean via [presubmit vs postsubmit test
gating](presubmit-vs-postsubmit-test-gating.md).
