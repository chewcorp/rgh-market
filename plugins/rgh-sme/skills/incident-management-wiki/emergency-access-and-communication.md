---
type: concept
title: Emergency Access and Communication
description: Low-dependency breakglass access and communication paths, exercised as habit, that keep responders connected when normal infrastructure is down or compromised.
sources:
  - title: Building Secure and Reliable Systems
    resource: "Building Secure and Reliable Systems (Heather Adkins, Betsy Beyer, Paul Blankinship, Piotr Lewandowski, Ana Oprea, Adam Stubblefield), ch. 9"
---

Recovery assumes responders can reach the system and each other — exactly
what a severe outage or compromise may take away. Emergency access is the
deliberately minimal path to core administrative interfaces and responder
coordination that survives when normal infrastructure does not: the
smallest set of networks, access-control mechanisms, and recovery tools
that still preserves access controls, restricted to the people who need
access immediately while everyone else waits for them to restore normal
service.

Two design rules matter. First, emergency paths must not depend on the
same dynamic infrastructure they are meant to outlive: credentials derived
from single sign-on or federated identity, authorization via dynamic
network protocols, or communication hosted on infrastructure inside the
blast radius all fail together with what they depend on. Prefer static,
low-dependency alternatives (offline-capable credentials, pre-provisioned
alternate authentication, a communication channel with as few dependencies
as possible and reachable even when company systems are broken or
suspect). Credential lifetime is the sharpest tradeoff here: short-lived
credentials are good practice until the outage outlasts them and becomes a
lockout, so emergency credential validity must exceed any anticipated
outage. Second, emergency tooling should be the normal tooling with limits
turned up, not a separate system: an untested emergency push path will not
work when needed, while a regular path exercised daily only needs its rate
limits adjusted to become the emergency path.

The human half is habit. Rarely used breakglass tools plus stressed,
confused responders equals no access in practice — minimize the
distinction between normal and emergency processes so responders act from
muscle memory, fold emergency exercises into on-call routine (credential
refreshes, breakglass drills on a minimum cadence), and keep policies and
how-to guides where a responder under pressure can actually find them.
Validate all of this in [preparedness drills](preparedness-drills.md),
including the scenario where the usual channel itself is compromised —
see [adversary-aware recovery
communication](adversary-aware-recovery-communication.md) — so the answer
to "what do we do when chat is down" is decided before it matters.
