---
type: concept
title: Practice Fields for Management Teams
description: >
  Virtual worlds where management teams can experiment, replay decisions, and
  develop joint learning skills — the rehearsal space most teams lack.
sources:
  - title: "The Fifth Discipline: The Art and Practice of the Learning Organization"
    resource: "The Fifth Discipline (Senge), ch. 11"
  - title: "The DevOps Handbook: How to Create World-Class Agility, Reliability, and Security in Technology Organizations"
    resource: "The DevOps Handbook (Kim, Humble, Debois, Willis, Forsgren), ch. 19"
  - title: "The Site Reliability Workbook: Practical Ways to Implement SRE"
    resource: "The Site Reliability Workbook (Google SRE series), ch. 8, ch. 9"
---

A group of talented individual learners will not necessarily produce a learning
team — any more than talented athletes automatically form a great sports team.
[Team learning](team-learning.md) requires **practice fields**: constructed
representations of real-world complexity where experimentation is safe.

Donald Schon's reflective-practitioner framing treats practice as experimentation
in a virtual world — an architect's sketchpad where moves reveal that "building
shapes do not fit the slope" without irreversible cost. Sports teams and
orchestras rehearse: slow motion, isolated sections, repeated replay.
Advertising creative teams brainstorm and test in storyboards before client
presentations.

Management teams, by contrast, have abstract intellectual debates. Members
learn each other's opinions but lack storyboards or rehearsal — decisions on
specific situations are made under time pressure, each final as soon as made,
with no experimentation and no stepping back to reflect on how to decide better
together. The near-total absence of meaningful practice is probably the
predominant factor keeping management teams ineffective as learning units —
why [delusion of learning from experience](delusion-of-learning-from-experience.md)
persists for the most important decisions.

Basic conditions for a dialogue-practice session:

1. All members who need one another to act are present together.
2. Ground rules of [dialogue](dialogue-versus-discussion.md) are explained.
3. Ground rules are enforced — if anyone cannot [suspend assumptions](suspending-assumptions.md),
   the team names that it is now discussing, not dialoguing.
4. The team raises the most difficult, subtle, conflictual issues essential to
   its work.

Practice fields pair naturally with [systems thinking as learning language](systems-thinking-as-learning-language.md):
teams learn archetype vocabulary through use together, not lecture alone.

Senge's chapter 14 reinforces a recurring principle: **no practice, no learning**
— no sports team or orchestra would perform without rehearsing, yet organizations
routinely skip this for management work. Classrooms (passive, right-answer-oriented)
are poor practice environments; [practice fields](practice-fields-for-management-teams.md)
or rehearsal halls let people actively try, fail, and retry before "performance
fields" where results matter. Microworlds and simulations (e.g., Ford develops
these) are an evolving, more sophisticated form.

Roger Saillant distinguishes **"the camp"** from **"the hierarchy"**: the formal
management system (measures, roles, accountabilities, goals) versus time to talk
and connect more deeply, including difficult issues and emotions. A Northern
Ireland plant split along Catholic/Protestant lines used camp meetings to surface
what people valued beneath the conflict — mostly their children's futures.

Harley-Davidson separates the "management system" from **"the swirl"** — ongoing
organization-wide debate, experimentation, and testing of ideas. An idea crossing
**"the Wall of Fire"** becomes an organization-wide commitment; many ideas stay
in the swirl for years even with senior champions. Pushing for official top-down
adoption risks superficial buy-in without a way to legitimate exploration of
radical ideas — sometimes better to let them stay in the swirl.

Operations has its own practice fields. **Game days** rehearse
catastrophic failure on purpose: schedule the destruction of a data
center, give teams prep time to remove single points of failure and
build failover procedures, run drills of increasing intensity until
they feel like an average day. They surface **latent defects** —
problems visible only under injected fault, such as recovery tooling
that the orchestrated failure itself disables. Google's DiRT program
(earthquake disconnects campus, data centers lose power) repeatedly
taught the same meta-lesson: the overlooked area is business process
and communication — bridges that hold fifty people, diesel purchases
needing a personal credit card, engineers who never learned the
conference bridge. Lighter-weight versions work too: **Wheel of
Misfortune** mock-incident role-plays for on-call onboarding, and
Failure Fridays that rotate responders through weekly injected
failures. Debrief every drill — the report on what went well and
poorly is where the value is captured (The DevOps Handbook, ch. 19;
The Site Reliability Workbook, ch. 8–9).
