---
type: concept
title: Adversary-Aware Recovery Communication
description: Running incident coordination over channels and tooling the attacker cannot see when the adversary may still be present.
sources:
  - title: Building Secure and Reliable Systems
    resource: "Building Secure and Reliable Systems (Heather Adkins, Betsy Beyer, Paul Blankinship, Piotr Lewandowski, Ana Oprea, Adam Stubblefield), ch. 18"
---

When an active attacker may still hold access, every coordination channel
is suspect: email, chat, bug trackers, calendars, and code review tools
the team normally relies on can all be under observation. A recovery plan
discussed over a compromised channel tells the adversary what is coming —
which systems will be rebuilt, in what order — and invites counter-moves
such as spreading to uncompromised systems or destroying what remains.

Move investigation and recovery coordination onto infrastructure outside
the broadest plausible scope of compromise before executing: a fresh
messaging system, clean responder machines, and documentation stores the
attacker cannot reach (air-gapped machines, whiteboards, even notecards
as a starting point). Confirm with the investigation team whether the
intended recovery tooling itself is compromised — a tainted configuration
server or backup-restore tool will re-compromise everything rebuilt from
it — and if it is, remediate that tooling first or bootstrap from a clean
parallel copy.

The same adversarial logic governs timing. The default is to wait until
the attack is fully understood before ejecting the attacker, so the
ejection lands everywhere at once instead of teaching the adversary what
is known. Break that rule only when the attacker is doing active,
unacceptable harm (exfiltration, destruction); then the ejection becomes a
chess game entered knowingly, with every move weighed for how the human
on the other side will react. See [security incident response
constraints](security-incident-response-constraints.md) for why this
need-to-know, minimal-footprint posture replaces the open-bridge norm of a
reliability outage, and [parallel investigation and recovery
teams](parallel-investigation-recovery-teams.md) for the tight
investigator–recovery loop that keeps the plan aligned with what is
actually known.
