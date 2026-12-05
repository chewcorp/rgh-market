---
type: concept
title: CI as Alerting
description: >
  Treat continuous integration as the left shift of production alerting —
  both exist to surface actionable problems quickly, and CI policy can borrow
  SRE monitoring discipline instead of demanding absolute green.
sources:
  - title: "Software Engineering at Google"
    resource: "Software Engineering at Google (Winters, Manshreck, Wright), ch. 25"
---

# CI as Alerting

Production monitoring and CI serve the same purpose: identify problems as
quickly as reasonably possible. Monitoring watches how live systems respond
to change; CI watches how software responds to changes in its environment
*before* deployment — unit and integration tests are the presubmit analogue
of probers and metric thresholds.

Both domains emphasize **fidelity and actionable signals**. Tests should fail
only when an important invariant is violated, not because the test is
brittle. A flaky test firing every few CI runs is as harmful as a spurious
page every few minutes — if it isn't actionable, it shouldn't alert; if it
isn't violating real system invariants, it shouldn't fail the build.

The signal taxonomy parallels monitoring:

- **Localized signals** — unit tests; cause-based alerts on isolated
  statistics.
- **Cross-dependency signals** — integration and release tests; black-box
  probing. Higher fidelity, higher cost in flakiness, resources, and debug
  difficulty.

Shared failure modes include **brittle cause-based alerts** (thresholds
without connection to user-perceived health) and **brittle tests** (asserting
byte-identical output instead of semantic equivalence). Both can still help
debug a larger incident but shouldn't be the primary gate.

SRE's error-budget framing — 100% uptime is the wrong target — applies to
CI as well:

1. **100% green is expensive** — pursuing it literally risks a race between
   testing and submission, like chasing perfect uptime.
2. **Not every failure is equal** — silencing an alert when the service is
   unaffected is correct; similarly, disabling a test known to fail for
   irrelevant reasons is reasonable until [known failure suppression in
   CI](known-failure-suppression-in-ci.md) can track it formally.
3. **Blanket "no commits unless green" policies are often misguided** —
   investigate failures before compounding them, but when root cause is
   understood and clearly won't affect production, blocking all commits is
   unreasonable.

Reframing CI this way connects [build quality in](build-quality-in.md) to
[presubmit vs postsubmit test gating](presubmit-vs-postsubmit-test-gating.md):
presubmit should optimize for actionable early signal, not absolutist
pass rates.
