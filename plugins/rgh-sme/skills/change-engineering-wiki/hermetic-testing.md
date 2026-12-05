---
type: concept
title: Hermetic Testing
description: >
  Run tests against a self-contained environment with no external production
  dependencies so results are deterministic, isolated, and safe to gate on
  presubmit.
sources:
  - title: "Software Engineering at Google"
    resource: "Software Engineering at Google (Winters, Manshreck, Wright), ch. 25"
---

# Hermetic Testing

**Hermetic tests** run against a test environment — application servers and
resources — that is entirely self-contained with no external dependencies
such as live production backends. Live backends make larger-scoped tests
unreliable; hermetic backends are especially valuable on presubmit where
stability matters most.

Two properties drive the pattern:

- **Determinism** — inputs don't change because of outside dependencies, so
  re-running the same application and test code should reproduce results.
  Hermetic servers still have local nondeterminism (clock, RNG, races), but
  a failure usually indicates a change in application code or tests — not
  ambient production state. Reruns hours or days later remain interpretable,
  which supports [CI culprit finding](ci-culprit-finding.md).
- **Isolation** — production problems don't affect hermetic tests, and
  hermetic runs don't affect production. Tests on the same machine avoid
  network fragility; success doesn't depend on who runs the test, enabling
  cross-team execution.

Implementation options sit on the [SUT hermeticity vs
fidelity](sut-hermeticity-vs-fidelity.md) curve:

- **Fakes** — cheaper than real backends but limited fidelity and maintenance
  cost.
- **Fully hermetic stack** — start the entire application sandboxed; feasible
  for smaller systems; some large teams start hundreds of servers per
  presubmit when built for it from the start.
- **[Record replay dependency isolation](record-replay-dependency-isolation.md)**
  — cheaper at scale: record live responses on post-submit, replay
  hermetically on presubmit.

A fully hermetic presubmit move can cut runtime sharply and eliminate most
flakiness — failures become easy to bisect and roll back. Nonhermetic tests
often migrate to post-submit, where failures accumulate and may be disabled
if teams lack time to investigate — better than blocking all development,
but production risk rises.

Hermetic testing reduces instability in larger-scoped tests and helps
isolate failures, addressing major CI challenges, at the cost of more
resources and slower setup. Most teams combine hermetic and live backends
across pipeline stages per [presubmit vs postsubmit test
gating](presubmit-vs-postsubmit-test-gating.md).
