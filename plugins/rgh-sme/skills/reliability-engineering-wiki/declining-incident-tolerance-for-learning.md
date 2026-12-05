---
type: concept
title: Declining Incident Tolerance for Learning
description: >
  As an organization gets better at fixing outages, it should deliberately
  lower the severity threshold that triggers investigation — treating
  near-misses and weak failure signals as learning opportunities before they
  become budget-burning incidents.
sources:
  - title: The DevOps Handbook
    resource: "The DevOps Handbook, 2nd Edition (Kim, Humble, Debois, Willis, Forsgren), ch. 19"
---

Mature reliability organizations do not keep the same definition of
"problem" forever. Once major outages become rare, the next source of
learning is **weaker failure signals** — near-misses, small SLO nibbles,
latent defects surfaced by [chaos engineering](chaos-engineering.md) — that
would have been ignored when the team was drowning in Sev-1s.

Paul O'Neill's safety program at Alcoa is the canonical non-software
example: after workplace accidents fell, leadership began treating
near-miss reports with the same seriousness as actual injuries. Steven
Spear observed that safety problems often reflected process ignorance that
would also show up as quality, timeliness, or yield issues — fixing weak
signals early prevents expensive failures later. The NASA Columbia disaster
is the cautionary mirror image: engineers reported foam strikes as
anomalous, but a standardized, compliance-driven culture treated them as
known maintenance noise until the weak signal became catastrophic.

For service-level management, declining tolerance means:

- **Tightening internal thresholds before external SLOs move.** A team
  running comfortably inside its [error budget](error-budget.md) can still
  page on precursors — rising burn rate on a dependency, a canary that
  almost failed, a [game day](game-day-exercises.md) that exposed a latent
  single point of failure — because those are cheaper learning events than
  waiting for user-visible budget consumption.
- **Treating technology work as experimental, not purely procedural.**
  Every deploy, load test, and production change is a hypothesis about
  system behavior; weak signals are the data point that tells you the
  hypothesis was wrong before users pay the full price.
- **Pairing with budget headroom for deliberate risk.** High-performing
  teams ship more often and therefore have more production failures in
  absolute terms, but lower change-failure rates — see [using error budget
  surplus for experimentation](error-budget-surplus-for-experimentation.md).
  Lower incident tolerance is sustainable only when failures are cheap to
  detect, contain, and learn from.

This is a reliability-discipline practice, not a culture slogan: the
mechanism is measurable thresholds, recorded near-misses, and SLO reviews
that ask whether the organization is still seeing weak signals or has gone
blind again.
