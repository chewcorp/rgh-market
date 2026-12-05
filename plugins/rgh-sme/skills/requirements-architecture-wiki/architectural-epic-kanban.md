---
type: concept
title: Architectural Epic Kanban
description: >
  A four-queue visible system with WIP limits for reasoning about,
  analyzing, and deciding large crosscutting architectural initiatives
  before any implementation commitment.
sources:
  - title: "Agile Software Requirements: Lean Requirements Practices for Teams, Programs, and the Enterprise"
    resource: "Agile Software Requirements: Lean Requirements Practices for Teams, Programs, and the Enterprise (Dean Leffingwell), ch. 21"
---

Large crosscutting architectural epics — spanning teams, products,
components, or business units — exist to fix what local initiative
cannot: duplicated investment in common technology built differently by
every team, and inconsistent user experiences for customers doing
conceptually the same thing across products. Local team-controlled
redesigns do not need this machinery; anything "a pretty big deal"
does.

All architectural work in process must be visible, governed by WIP
limits at two nested scopes: a **local** limit keeping the architecture
team to what it can actually execute instead of thrashing across too
many starts, and a **global** limit constraining upstream portfolio work
driving new architectures and downstream development work building them
simultaneously. Work flows through four queues:

1. **Funnel** — problem and solution needs from roadmaps, disruptive
   opportunities, compatibility problems, and duplicate-investment
   concerns. No WIP limit; ranked by epic weight (potential value over
   effort, times investment-theme alignment) against an entry
   threshold.
2. **Backlog** — epics warranting discussion-level investment, roughly
   sized with a preliminary value estimate. WIP-limited; top-ranked by
   Cost of Delay get pulled into Analysis as space opens, aged-out
   items escalate or die.
3. **Analysis** — rigorous work under an assigned epic owner: workshops,
   modeling, design alternatives, development collaboration, market
   validation, and a lightweight business case ending in an explicit
   GO/NO-GO recommendation. "No" is an acceptable, expected answer —
   weighed against the opportunity cost of every other epic at similar
   maturity, decided by whoever holds fiduciary responsibility.
4. **Implementation** — ownership transitions to development teams at
   release-planning boundaries, where the epic splits into features and
   stories and the flow system is complete for that epic. The central
   question the business case must already have answered: how, exactly,
   do we intend to do it — internal development (preferred, growing
   in-house competence), a new team to build runway, outsourced
   development, or a purchased solution.

Analysis-stage collaboration is dual: with development (the
intentionally emergent architecture partnership of system architects,
tech leads, and teams) and with the business (whoever can best judge
final value, whose active buy-in is essential rather than formal —
without it the epic is doomed and should be dropped). This is the
operating procedure behind [architectural
runway](architectural-runway.md): runway names the inventory, this
kanban governs its replenishment.
