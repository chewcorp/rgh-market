---
type: concept
title: Seeking Ever-Weaker Failure Signals
description: >
  As an organisation gets better at solving problems it must lower its threshold
  for what counts as a problem, or learning stalls exactly when the remaining
  risks become invisible.
sources:
  - title: The DevOps Handbook
    resource:
      "The DevOps Handbook (Kim, Humble, Debois, Willis, Forsgren), ch. 19"
  - title: Managing the Unexpected
    resource:
      "Managing the Unexpected (Karl E. Weick and Kathleen M. Sutcliffe), ch. 1"
  - title: Managing the Unexpected
    resource:
      "Managing the Unexpected (Karl E. Weick and Kathleen M. Sutcliffe), ch. 4"
---

Steven Spear's characterisation of resilient organisations: they are "skilled at
detecting problems, solving them, and multiplying the effect by making the
solutions available throughout the organization … responding to crises is not
idiosyncratic work. It is something that is done all the time. It is this
responsiveness that is their source of reliability."

Sustaining that responsiveness requires a moving threshold: as incidents become
rare, what counts as an "incident" must shrink, so the learning stream never
dries up. Alcoa under Paul O'Neill is the model — once workplace accidents
became rare, O'Neill extended his 24-hour notification requirement to
_near-misses_ (see the Alcoa case in [Vision Zero](vision-zero.md)). Spear's
observation on what that surfaced: safety problems "reflected process
ignorance," and the same ignorance was manifesting as quality, timeliness, and
yield problems — weak safety signals were a window into systemic health
generally.

Signals may be meaningful outside the activity where they appear. Abnormally
frequent consumable replacement, minor injuries, or late starts can reveal
degradation that the formal safety indicators do not name. Compare rates across
units and time, and ask what upstream condition could make the local anomaly
ordinary.

Why the lowering matters:

- In mature systems, strong signals are gone by construction; what remains
  before a catastrophe are weak, ambiguous ones — and whether those are
  investigated or dismissed is a mindset question
  ([ambiguous threats](ambiguous-threats.md)).
- The reported-event stream maps survivable trouble, not fatal vulnerability
  ([Wald's bomber paradox](walds-bomber-paradox.md)); lowering the tolerance
  pushes attention toward
  [normal work and its workarounds](studying-normal-work.md), where drift
  actually lives.
- A falling incident count read as "we can relax" is the overconfidence
  [chronic unease](chronic-unease.md) exists to counter; read correctly, it is
  the cue to lower the threshold another notch.
- Rather than waiting for passive indicators, organisations can actively
  generate and test responses to weak signals using [controlled failure
  injection](controlled-failure-injection.md).


The precondition is cheap, safe reporting: people only surface near-misses and
oddities in a culture where messengers are trained rather than shot
([Westrum](westrum-typology.md),
[blame suppresses reporting](blame-suppresses-reporting.md)).

Weak signals require a deliberately disproportionate response while they are
still cheap to investigate and contain. A difficult test burn, several nearby
escapes, a scale mismatch, or a delayed resource request may each look minor;
their accumulation is the warning. Once the discrepancy becomes undeniable, the
response options are usually fewer and more expensive.
