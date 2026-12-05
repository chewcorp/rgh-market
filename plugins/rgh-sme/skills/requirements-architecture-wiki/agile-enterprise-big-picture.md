---
type: concept
title: Agile Enterprise Big Picture
description: >
  A three-level organizational model — Team, Program, Portfolio — that
  maps lean-agile requirements artifacts and practices to the scale at
  which work is planned, prioritized, and delivered.
sources:
  - title: "Agile Software Requirements: Lean Requirements Practices for Teams, Programs, and the Enterprise"
    resource: "Agile Software Requirements: Lean Requirements Practices for Teams, Programs, and the Enterprise (Dean Leffingwell), ch. 2"
---

The Agile Enterprise Big Picture is a single reference model organizing
requirements practice across three organizational levels, each adding
artifacts and roles only as scale demands them. The requirements elements
on the diagram are described as a proxy for the value stream — what flows
from intent to delivered software — rather than as a separate process
layer sitting beside development.

At **team** level, agile teams of roughly seven members define, build, and
test [user stories](user-story.md) in repeating iterations; each team
owns a prioritized team backlog. Teams may be organized around vertical
**feature** delivery or horizontal **component** infrastructure, and most
enterprises mix both. Quality ownership stays with the team even when
testers are matrixed from a separate QA organization.

At **program** level, multiple teams coordinate on larger systems through
a [Vision document](vision-document.md), a program backlog of features,
and [release planning](potentially-shippable-increment.md) that aggregates
iterations into a potentially shippable increment. Features carry
deliberately coarse estimates so precision does not tempt premature
elaboration. A [roadmap confidence gradient](roadmap-confidence-gradient.md)
documents intent for future releases without treating far-out plans as
commitments.

At **portfolio** level, investment themes, epics, a portfolio vision, and
a portfolio backlog govern how the enterprise allocates resources across
programs. [Architectural runway](architectural-runway.md) is maintained
continuously at this level so future feature delivery is not blocked by
infrastructure that should have been built ahead of demand. See the
[requirements pyramid](requirements-pyramid.md) for how themes, epics,
features, and stories relate across these layers.
