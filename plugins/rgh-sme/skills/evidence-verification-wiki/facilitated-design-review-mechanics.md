---
type: concept
title: Facilitated Design Review Mechanics
description: >
  A neutral facilitator, a scribe, agreed scope, full-attendance timeboxing, and
  a big-picture-first agenda keep a technical review checkable instead of
  performative.
sources:
  - title: "The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling, 3rd Edition"
    resource: "The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling, 3rd Edition (Kimball, Ross), ch. 11"
---

# Facilitated Design Review Mechanics

A review that is supposed to verify a design needs mechanics that protect the
verification work from process failure:

- **Right-sized invitation.** Invite the modeling team, the builders who must
  live with the design, and business-knowledgeable people — but not a crowd.
  Twenty-five observers turn a working review into an audience.
- **A named facilitator** who keeps the team on track, enforces ground rules,
  bans side conversations and out-of-scope spirals. Neutrality matters when the
  politics are loaded; involvement matters when the domain is subtle.
- **Agreed scope in advance** plus a full-team calendar block with no floating
  in and out, in one consistent room.
- **Attitudes checked at the door**: prior decisions are not defended, laptops
  and phones stay off unless needed for the work itself.
- **A scribe** capturing discussions and decisions as they happen, so the
  review leaves an auditable trail rather than a shared memory that decays —
  see [review as historical record](review-as-historical-record.md).
- **Big picture first.** Start at the highest-level artifact (the bus matrix,
  the architecture overview), settle the central claim (the grain, the core
  decision), then peel back layers toward detail. Tough issues are taken in
  order, never deferred to the last afternoon slot where fatigue buries them.
- **Recap with owners and dates.** Close by restating assignments, due dates,
  and the follow-up, and schedule re-reviews on a cadence (every 12–24 months),
  treating design change as success rather than failure.

Each mechanic removes one predictable way a review produces agreement without
verification: the wrong people, the unchecked facilitator, the drifting scope,
the partial attendance, the defensive posture, the detail-first agenda that
never reaches the load-bearing assumption. Collect independent positions first
via [pre-review independent homework](pre-review-independent-homework.md), and
confirm shared understanding with concrete instances as in
[sketch sample rows to verify shared understanding](sketch-sample-rows-to-verify-shared-understanding.md).
