---
type: concept
title: Operations as a Software Engineering Problem
description: >
  Site Reliability Engineering treats operations as a function to be designed
  by software engineers — building software systems that run and manage
  production automatically rather than performing manual operation.
sources:
  - title: Site Reliability Engineering
    resource: "Site Reliability Engineering (Beyer, Jones, Petoff, Murphy), ch. 1"
---

# Operations as a Software Engineering Problem

The founding definition of Site Reliability Engineering is organizational
and technical at once: it is what happens when a software engineer is
tasked with designing an operations function. That framing changes the
default output of an operations team from manual intervention to software
systems — automation platforms, control planes, and tooling that run and
manage production without a human executing each step.

The foundational rule that follows is explicit: build software to operate
the platform automatically, eliminating manual operation. Manual work that
remains is treated as debt to be engineered away, not as the team's core
competency — see [toil](toil.md) and [the case for eliminating
toil](case-for-eliminating-toil.md). The guaranteed engineering time in
[the toil budget](toil-budget.md) exists precisely so this building work
isn't crowded out by reactive tickets.

This is the mandate behind [software-engineering rigor for operational
tooling](software-engineering-rigor-for-ops-tooling.md): once operations
is a software problem, the tools that perform it are production software
and deserve the same design, review, and testing discipline. The
[automation maturity spectrum](automation-maturity-spectrum.md) describes
how individual operational tasks move from manual execution toward that
goal over time.

The contrast with the traditional model — where operations teams scale by
hiring people to do manual work and develop skill in intervention rather
than automation — is [the sysadmin model's automation
ceiling](sysadmin-model-automation-ceiling.md).
