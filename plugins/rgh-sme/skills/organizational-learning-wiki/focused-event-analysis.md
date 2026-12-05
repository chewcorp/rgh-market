---
type: concept
title: Focused Event Analysis
description: >
  A cross-disciplinary meeting after a failure to understand contributing
  factors and improve the system rather than assign blame.
sources:
  - title: The Fearless Organization
    resource: "The Fearless Organization (Edmondson), ch. 7"
  - title: "Site Reliability Engineering"
    resource: "Site Reliability Engineering (Beyer, Jones, Petoff, Murphy), ch. 15"
  - title: "The DevOps Handbook: How to Create World-Class Agility, Reliability, and Security in Technology Organizations"
    resource: "The DevOps Handbook (Kim, Humble, Debois, Willis, Forsgren), ch. 19"
  - title: "The Site Reliability Workbook: Practical Ways to Implement SRE"
    resource: "The Site Reliability Workbook (Google SRE series), ch. 10"
---

Focused event analysis (FEA) is a standing ritual for learning from
[complex failures](failure-taxonomy.md). After an event, everyone whose work
touched it meets to share observations from multiple perspectives — like the
blind men and the elephant, but aimed at identifying contributing factors to
improve the system rather than assign blame.

People leave FEAs not feeling blamed but empowered, with deeper appreciation
of interdependence, and remain willing to keep reporting. Combined with
blameless reporting policies, FEAs exemplify
[responding productively to voice](responding-productively-to-voice.md).

The operating assumption is blamelessness as method, not kindness:
human operators act with good intentions on the information available
to them, so failures trace to design, tooling, or process gaps rather
than malice or incompetence — and engineers who can report mistakes
openly without fear of punishment produce the organization's learning
(Site Reliability Engineering, ch. 15). Lessons compound through
**postmortem reading groups**, where teams review recent postmortems
together to spread findings across team boundaries, and through
leadership audit of action-item closure so systemic fixes actually
get built. See [local discoveries into global
improvements](local-discoveries-into-global-improvements.md).

Retrospective craft protects the inquiry. Build the timeline from
multiple perspectives using evidence — chat logs for actions and
times, telemetry for observed effects — with a trained, uninvolved
facilitator for early sessions. Disallow counterfactual
"would-have/could-have" statements: they describe the system as
imagined rather than the system that exists. Ask instead why the
action made sense to the person at the time ("We're trying to
prepare for a future where we're as stupid as we are today" —
HubSpot opens every retrospective this way). Design genuine
countermeasures with an owner and a target date — new tests,
telemetry, peer-review gates, rehearsal in game days — never "be
more careful." Publish notes, timelines, and artifacts org-wide by
default; some organizations refuse to close an incident until the
retrospective is done, and some publish sanitized postmortems
publicly (The DevOps Handbook, ch. 19).

Sustain the ritual with incentives, not just templates. Model and
enforce blameless language — reframing accusatory statements into
system-focused ones, even coaching upward when a senior leader slips
into blame. Reward closeout, not just authorship: incentivize
action-item completion, publicize reliability improvements, celebrate
postmortem authors as domain experts, run FixIt weeks with
leaderboards for closing items. Share through reading clubs,
Wheel-of-Misfortune replays of real postmortems with the original
commander present, and weekly outage digests. Watch the failure
patterns: people avoiding association with postmortem work (counter
with blameless tone and celebrated examples), blameful leadership
language undoing the culture, overloaded teams producing weak
postmortems that seed recurrence (protect writing time), and repeat
incidents signaling systemic problems worth cross-incident review.
Publish promptly — within about a week — while memory is fresh; a
postmortem without subsequent action is indistinguishable from none
(The Site Reliability Workbook, ch. 10).

Children's Hospital's FEA practice, instituted under Julie Morath, became a
model for turning [dangerous silence](dangerous-silence.md) into system
improvement.
