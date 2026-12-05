---
type: concept
title: Pushing Quality Closer to the Source
description: >
  Quality and safety decisions belong where the work is performed, because
  distance between deciders and doers degrades decision quality and weakens the
  feedback that drives learning.
sources:
  - title: "The DevOps Handbook: How to Create World-Class Agility, Reliability, and Security in Technology Organizations"
    resource: "The DevOps Handbook (Kim, Humble, Debois, Willis, Forsgren), ch. 3"
---

In complex systems, adding inspection steps and approval processes can
*increase* the likelihood of future failure. Approval effectiveness falls the
further decision-making sits from where work is performed: distant approvers
decide with inadequate context or simply rubber-stamp, while the added wait
lengthens cycle time, weakens cause-and-effect feedback, and reduces learning.
The book's ineffective-control patterns are familiar — another team assigned
tedious manual tasks the requester could automate and self-run, approvals from
busy people distant from the work, voluminous documentation that goes stale
immediately, large batches pushed to committees and queued for response.

The countermeasure is making quality everyone's responsibility at the point of
action: peer review for change assurance, automated QA and security checks
developers can run on demand, developers able to deploy their own changes.
Gary Gruver's formulation: "It's impossible for a developer to learn anything
when someone yells at them for something they broke six months ago" — feedback
must arrive in minutes, not months. Fast, local feedback tightens the loop
between action and consequence that [delays in
systems](delays-in-systems.md) otherwise break, and it keeps the
[threshold for weak signals](lowering-the-threshold-for-weak-signals.md) low
by making small deviations visible to the people who can act on them. Lean's
companion principle names the direction: the most important customer is the
next step downstream, so design empathically for the internal consumer of your
output rather than only the external one.
