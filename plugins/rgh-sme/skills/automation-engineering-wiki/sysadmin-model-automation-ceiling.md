---
type: concept
title: Sysadmin Model Automation Ceiling
description: >
  The traditional split between development and operations teams creates
  organizational friction and an O(N) headcount scaling curve because ops
  skill develops toward manual intervention rather than building systemic
  automation.
sources:
  - title: Site Reliability Engineering
    resource: "Site Reliability Engineering (Beyer, Jones, Petoff, Murphy), ch. 1"
---

# Sysadmin Model Automation Ceiling

In the traditional sysadmin model, development and operations are separate
teams with opposing incentives: developers optimize for feature velocity and
change, while sysadmins optimize for service stability and risk minimization.
Developers build features and hand them to operations; operations deploys
and runs them. That split produces operational friction on every release and
makes automation a secondary concern — neither side owns the end-to-end
problem of running the system at scale.

Three structural drawbacks follow, each reinforcing the others:

- **Linear headcount scaling**: operational load grows O(N) with service
  size and traffic, so keeping up means hiring proportionally more people.
  See [the case for eliminating toil](case-for-eliminating-toil.md) for why
  automation breaks this curve.
- **Skill misalignment**: operators become expert at manual intervention —
  restarting services, typing configuration, working tickets — rather than
  at the systemic software fixes that would eliminate those interventions.
  The team's competence develops in the direction of absorbing toil, not
  removing it.
- **Operational friction**: the dev/ops boundary becomes a coordination tax
  on every change, slowing both velocity and reliability improvements.

[Treating operations as a software engineering
problem](operations-as-software-engineering-problem.md) is the alternative:
one team designs software systems to run production automatically, with
[engineering work](engineering-work-vs-toil.md) directed at permanent
automation rather than repeated manual execution.
