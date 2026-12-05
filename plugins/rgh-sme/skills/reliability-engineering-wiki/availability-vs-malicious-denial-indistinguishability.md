---
type: concept
title: Availability vs Malicious Denial Indistinguishability
description: >
  From the victim's perspective, a deliberate denial-of-service attack often
  looks identical to a legitimate traffic spike or a latent design flaw — so
  availability SLIs and capacity planning must cover both without assuming
  malice is the only way load becomes catastrophic.
sources:
  - title: Building Secure and Reliable Systems
    resource: "Building Secure and Reliable Systems (Adkins, Beyer, Blankinship, Lewandowski, Oprea, Stubblefield), ch. 1"
---

**Availability** sits on the overlap between reliability and security: an
adversary can engineer overload, but so can your own users acting in good
faith. A distributed denial-of-service (DDoS) flood, a buggy client
release that synchronizes retries, a major news event that drives millions
of near-identical queries, and an earthquake that spikes "near me" searches
all produce the same symptom at the [SLI](service-level-indicator.md) layer
— elevated error rates, rising latency, or outright unavailability — with
no reliable label in the metrics stream telling you which cause you are
fighting.

That indistinguishability has direct consequences for service-level
management:

- **Good-event definitions stay user-journey shaped.** Whether the overload
  is malicious or organic, the user still could not complete the journey;
  the [error budget](error-budget.md) consumes either way.
- **Capacity and resilience defenses double as abuse defenses.** [Load
  shedding](load-shedding.md), [graceful degradation](graceful-degradation.md),
  [distinct failure domains](failure-domain.md), and rate-aware frontends
  protect availability against both adversaries and accidental flash crowds
  — the BSRS password-manager incident was triggered by an employee-wide
  email announcing a WiFi password change, not an attacker.
- **Alerting on symptoms, not attribution, is correct.** Symptom-based
  paging (see [symptom-based alerting](symptom-based-alerting.md)) on
  saturation and user-visible errors remains the right operational posture;
  distinguishing attack from accident is a follow-on investigation concern,
  not a prerequisite for treating the outage as budget-consuming.

Risk assessment still diverges once you move from measurement to response:
reliability work can often assume roughly independent component failures
when composing [dependency reliability](dependency-reliability-composition.md)
and planning around [error budgets](error-budget.md), whereas security
response may require restricting information sharing. The measurement layer
should not wait for that distinction.
