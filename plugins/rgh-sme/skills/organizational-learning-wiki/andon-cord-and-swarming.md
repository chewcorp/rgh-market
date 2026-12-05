---
type: concept
title: Andon Cord and Swarming
description: >
  A signal anyone can pull when something seems wrong plus a mobilize-everyone
  response that stops new work — converting inevitable ignorance into shared
  knowledge before it spreads.
sources:
  - title: "The DevOps Handbook: How to Create World-Class Agility, Reliability, and Security in Technology Organizations"
    resource: "The DevOps Handbook (Kim, Humble, Debois, Willis, Forsgren), ch. 3"
---

Any worker or manager on a Toyota line can pull the Andon cord — for a
defective or missing part, or work taking longer than documented. The team
leader is alerted and works the problem immediately; if it is unresolved
within a set time (about 55 seconds in the book's example), the whole line
halts and the organization mobilizes until a countermeasure is found. The
technology analogue is an explicit Andon equivalent for production incidents
*and* earlier failures such as a broken build: the team swarms and blocks new
work from entering until the issue is resolved — the "stop the line"
discipline behind continuous integration and deployment as single-piece flow.

Swarming's purpose, per Steven Spear, is to contain a problem before it
spreads and to diagnose and treat it so it cannot recur — "converting
inevitable up-front ignorance into knowledge." Three things happen at once:
the problem is stopped from progressing downstream, where repair cost grows
exponentially; the work center is stopped from starting new work likely to
introduce further errors; and recurrence in the very next cycle is prevented.
This is the Shewhart plan-do-check-act cycle accelerated to real time: only
by swarming ever-smaller problems discovered ever-earlier can catastrophe be
deflected, because "when the nuclear reactor melts down, it is already too
late." Timing matters for a second reason: complex-system problems often come
from idiosyncratic interactions of people, process, product, place, and
circumstance that become impossible to reconstruct once memories fade.

The mechanism works only where pulling is safe and encouraged — a standing
[invitation to participate](inviting-participation.md) backed by
[institutionalised voice](institutionalising-voice.md), since in a pressured
moment people still assess whether asking for help will embarrass them (see
[psychological safety enables protocol
use](psychological-safety-enables-protocol-use.md)). Excella's consulting
teams show both the failure and the fix. A retrospective surfaced the "almost
dones" — developers reporting "almost done" day after day without raising
blockers as they occurred. The team built an Andon analogue (a Slack `andon`
command paging the team, plus a rotating red light and inflatable tube man)
with two rules: when pulled, everyone stops to find a resolution path; pull
whenever stuck or needing help. Cycle time fell at first, then rose to an
all-time high near 11 days when people stopped pulling — from fear of asking
for help and disturbing teammates. Redefining the trigger from "pulled when
stuck" to "pulled whenever the team's *opinion* is needed" sharply increased
pulls and cut cycle time, and the practice scaled product-wide. The
counterintuitive lesson, per CTO Jeff Gallimore: interrupting individual flow
is exactly the point when it serves team flow.
