---
type: concept
title: Transparent Public Status
description: Publishing a live public status dashboard during incidents so users self-serve impact information and trust the response instead of flooding support.
sources:
  - title: The DevOps Handbook
    resource: "The DevOps Handbook (Gene Kim, Jez Humble, Patrick Debois, John Willis, Nicole Forsgren), Appendices 1-10"
---

A public health dashboard is the stakeholder-facing half of incident
communication — the complement to the responder-side discipline in
[incident bridge communication
patterns](incident-bridge-communication-patterns.md). During an outage,
broadcasting impact and progress from one obvious destination beats
answering the same question one-to-one: users can self-diagnose whether a
problem is systemic or local without contacting support, which both lowers
support load and frees responders for actual resolution instead of status
duty.

The deeper payoff is trust. Customers betting their business on a service
need confidence they will not be left uninformed while it is broken —
real-time transparency during trouble builds more trust than the outage
itself destroys, while silence invites users to hunt for news in forums
and social channels and assume the worst. Treat the dashboard as standing
incident infrastructure, maintained before it is needed, not something
assembled mid-incident.
