---
type: concept
title: Short-Term Mitigation Debt
description: Treating expedient incident mitigations as explicitly tagged, expirable technical debt with a named path back to the canonical fix.
sources:
  - title: Building Secure and Reliable Systems
    resource: "Building Secure and Reliable Systems (Heather Adkins, Betsy Beyer, Paul Blankinship, Piotr Lewandowski, Ana Oprea, Adam Stubblefield), ch. 18"
---

Ejecting an attacker fast often means accepting the least-bad option:
hand-editing a live router config while bypassing peer review, isolating
a compromised database on its own network instead of rebuilding it,
leaving a quarantined asset online because it is mission-critical. Each
is a loan against future work, and each fails the same way — the
"temporary" state persists because nobody marked it, nobody owned its
removal, and a newcomer later un-quarantines it or builds on it as if it
were the designed state.

Before accepting the debt, force five answers into the recovery checklist:
how and when the stopgap gets replaced or removed; who owns it for its
whole lifetime and has agreed to pay it off; how it will be recognizable
as short-term (code comments, descriptive commit messages, a debt tag
visible to anyone working nearby); how a future engineer with no incident
context can prove it is safe to remove; and what happens if it lives far
longer than intended — a two-week isolation that stretches to six months
must still be safe. Quarantined assets get the same treatment physically:
visible marking plus a tracked list (MAC addresses, monitored for
reappearance) covered explicitly in the checklist and the postmortem.

The postmortem then sorts the debt into horizons: short-term initiatives
that are small and fast (patch cadence, two-factor rollout, vulnerability
discovery) versus long-term program changes (new backbone encryption,
dedicated security team, architecture shifts) — each with an explicit
owner. That split is what keeps [action-item
quality](action-item-quality.md) honest: the stopgap is recorded as debt
to be retired, not mistaken for the fix.
