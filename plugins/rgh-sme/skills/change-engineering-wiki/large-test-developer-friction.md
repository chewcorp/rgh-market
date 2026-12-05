---
type: concept
title: Large Test Developer Friction
description: >
  Larger tests must stay reliable, fast, and scalable enough for presubmit
  and post-submit CI — otherwise developers skip them, land bad changes,
  and roll back later.
sources:
  - title: "Software Engineering at Google"
    resource: "Software Engineering at Google (Winters, Manshreck, Wright), ch. 16"
---

# Large Test Developer Friction

A developer-friendly test is **reliable** (actionable pass/fail, not
flaky), **fast** (doesn't block flow), and **scalable** (runnable at CI
volume). Larger tests often violate all three — more infrastructure
flakiness, longer setup, resource collisions — so they need deliberate
workflow integration.

Many large tests don't fit standard hermetic CI (e.g., TAP) because they
are nonhermetic, flaky, or resource-heavy. They run on a **separate
post-submit continuous build**; presubmit execution is still encouraged
for author feedback when friction allows. Unified presubmit APIs and code-
review UIs should show both standard and large-test results together.

When presubmit cost is too high, tests run only post-submit and at release
— trading **change latency** and [CI culprit finding](ci-culprit-finding.md)
rollbacks against developer pain. Teams weigh friction vs continuous-build
reliability.

**Speed tactics:**

- Shrink scope or split one large test into parallel smaller ones.
- Replace naive **sleep-based waits** with polling, event handlers, or
  notification subscriptions — sleeps fail together under fleet overload and
  spiral reruns.
- Lower internal timeouts for colocated/hermetic SUTs; make production
  timeouts tunable for tests.
- Use prebuilt peer binaries when only a core is under test — closer to
  production's independent release cadence.

**Flakiness tactics:** reduce SUT scope ([hermetic
testing](hermetic-testing.md), [SUT hermeticity vs
fidelity](sut-hermeticity-vs-fidelity.md)); reactive waits; tune internal
timeouts so graceful degradation (e.g., serving no ad instead of 500)
doesn't look like broken code — failures must be obvious and timeouts easy
to adjust for test scenarios.

**Understandable failures:** clear assertion messages; for multi-process
tests, distributed request-ID correlation beats useless cross-boundary stack
traces; include owner contact info.

Keep large tests as small as fidelity allows — see [pairwise chained
integration tests](pairwise-chained-integration-tests.md).
