---
type: concept
title: Fail-Safe vs Fail-Secure Tradeoff
description: >
  Reliability-oriented designs often fail open so users can keep operating
  during outages, while security-oriented designs fail closed — and choosing
  the wrong default for your risk profile creates either availability incidents
  or exploitable vulnerabilities.
sources:
  - title: Building Secure and Reliable Systems
    resource: "Building Secure and Reliable Systems (Adkins, Beyer, Blankinship, Lewandowski, Oprea, Stubblefield), ch. 1"
---

When a dependency loses power or a control plane goes offline, many
reliability-minded components default to **fail safe** (also called **fail
open**): an electronic door lock stays unlocked so people can exit; a
service keeps accepting traffic rather than hard-stopping every request.
That behavior maximizes availability during benign failures — exactly the
kind of non-malicious outage [reliability engineering assumes will
happen](initial-vs-sustained-velocity.md).

Security-minded designs often invert the default to **fail secure** (fail
closed): the same door stays locked when power drops so an adversary cannot
walk through an outage-induced opening. That protects confidentiality and
integrity when someone is actively trying to exploit the failure mode.

Neither default is universally correct. The same [redundancy that raises
reliability](failure-domain.md) — a physical key bypass on an electronic
lock, a fire escape as a second exit — also expands the attack surface,
because an adversary only needs to find one working path. Service-level
management therefore has to treat "what happens when this component fails"
as an explicit design decision tied to the user journey: which failures are
acceptable to expose users to, and which must be blocked even at the cost of
a harder recovery (the password-manager outage in BSRS ch. 1 is the
poster case — recovery required HSM smart cards stored in safes whose
combinations lived in the very service that was down).

Operational least-privilege controls (see [least privilege for operational
reliability](least-privilege-for-reliability.md)) are the usual way to
thread the needle: limit standing authority and scope credentials so a fail
open during an incident does not silently grant an attacker (or a typo) a
broad blast radius, while still keeping emergency access paths fast enough
that they do not inflate MTTR.
