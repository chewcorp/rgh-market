---
type: concept
title: Security Incident Response Constraints
description: How active-adversary security incidents differ from reliability outages in team size, information sharing, and logging — constraints the same ICS framework must adapt to.
sources:
  - title: "Building Secure and Reliable Systems"
    resource:
      "Building Secure and Reliable Systems (Heather Adkins, Betsy Beyer,
      Paul Blankinship, Piotr Lewandowski, Ana Oprea, Adam Stubblefield),
      ch. 1"
---

Reliability and security incidents share the same need for timely,
coordinated response, but the presence of an adversary changes who should
be in the room and what they should see.

**Reliability incidents** benefit from responders with multiple
perspectives who can find and mitigate root cause quickly — the more eyes on
symptoms and hypotheses, the faster service restores. **Security
incidents** often require the smallest number of people who can fix the
problem effectively, so the adversary is not tipped off to the recovery
effort. Information flows on a **need-to-know** basis rather than the open
bridge norm of a production outage.

That tension extends to evidence: voluminous system logs can shorten time to
recovery during a reliability incident, but depending on what is logged,
those same logs may be a valuable target for an attacker — or may contain
credentials and personally identifiable information that must not leak
during a broader response. Security investigations may grow beyond company
boundaries or involve law enforcement; the initial compromise may be only
the visible tip of a larger campaign.

The operational answer is not two unrelated playbooks but one response
structure with mode-specific constraints. Google's **Incident Management at
Google (IMAG)** program — modeled on the [incident command
system](incident-command-system.md) — standardizes crisis response across
outages, natural disasters, and security events, with checklists, playbooks,
and protocols ready before an emergency. Google runs IMAG even for small
incidents to keep tools and processes exercised, complements it with
[preparedness drills](preparedness-drills.md) such as DiRT, and runs
offensive security exercises to surface vulnerabilities before an adversary
does.

Security failures can destroy a business in hours — the 2014 Code Spaces
attack took over administrative tools and deleted all data including
backups, putting the company out of business within hours — which makes
well-rehearsed collaboration and clear chain of command as critical for
security response as for reliability response, even when the audience inside
that chain must stay smaller.
