---
type: concept
title: Parallel Investigation and Recovery Teams
description: Staffing incident investigation and system recovery as two separate teams that run in parallel under one incident commander.
sources:
  - title: Building Secure and Reliable Systems
    resource: "Building Secure and Reliable Systems (Heather Adkins, Betsy Beyer, Paul Blankinship, Piotr Lewandowski, Ana Oprea, Adam Stubblefield), ch. 18"
---

Staff recovery as a team distinct from investigation, rather than handing
both jobs to the same responders. Three reasons force the split: the
investigation is long, detail-heavy work and its people are often exhausted
by the time recovery can start; recovery frequently has to begin while
investigation is still ongoing, so one group cannot do both serially; and
the skills differ — forensic and diagnostic skill versus the
day-to-day system expertise needed to rebuild to a known good state.

In the [incident command system](incident-command-system.md) the incident
commander and operations lead appoint a remediation lead to plan the
recovery while the investigation continues. The remediation lead assembles
people with relevant expertise — normally the teams that build and run the
affected systems day to day, plus security specialists for forensic or
vulnerability questions — and owns the recovery checklist. Investigation
and recovery then feed each other in a tight loop: new findings reshape
the recovery scope, and recovery plans are checked with investigators so
mitigations do not get bypassed by attacker behavior the team has not yet
understood.

Scale the structure to the incident: a single person can carry both halves
of a small recovery, while a complex one needs formal teams, frequent
syncs, a shared documentation repository, and peer review of the plan —
often run as short sprints with tight feedback loops. Never begin recovery
without at least a preliminary plan and checklist, even when planning and
execution overlap; and keep reliable notes during recovery itself, with
dedicated note-takers where possible, so mistakes can be unwound and the
record feeds the later [blameless postmortem](blameless-postmortems.md).
