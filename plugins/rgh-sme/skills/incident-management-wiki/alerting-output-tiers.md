---
type: concept
title: Alerting Output Tiers
description: The three SRE alerting outputs — page, ticket, and log/dashboard — and why only actionable user-impacting problems should wake a human on call.
sources:
  - title: "Site Reliability Engineering"
    resource: "Site Reliability Engineering (Betsy Beyer, Chris Jones, Jennifer Petoff, Niall Richard Murphy), ch. 1"
---

Monitoring and alerting should produce exactly one of three outputs, each
with a different response contract:

1. **Page**: requires immediate human intervention because of active or
   imminent user impact. This is [dispatch](dispatch-vs-notification.md),
   not FYI — it should wake someone on call.
2. **Ticket**: requires human action within hours or days, with no active
   user outage. Track it in a queue; do not page for it.
3. **Log or dashboard**: diagnostic information stored for historical review
   and post-hoc troubleshooting. No human action is expected in the moment.

Alerts must indicate actionable, real user-impacting problems. Routing
everything that crosses a threshold to a page destroys
[sustainable on-call design](sustainable-on-call-design.md) and trains
responders to ignore the pager. The discipline is to downgrade or automate
anything that does not need immediate human intelligence — see
[pager load management](pager-load-management.md) for driving volume down
once tiers are defined correctly.

During an active incident, pages are the tier that triggers
[emergency response triage](emergency-response-triage.md); tickets and
dashboards support investigation but should not substitute for a clear page
when users are already hurting.
