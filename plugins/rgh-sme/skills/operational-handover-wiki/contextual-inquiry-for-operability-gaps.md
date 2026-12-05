---
type: concept
title: Contextual Inquiry for Operability Gaps
description: Having developers observe how operators actually run a system in production to surface deployability, manageability, and operability gaps that documentation alone would miss.
sources:
  - title: "The DevOps Handbook"
    resource: "The DevOps Handbook (Kim et al.), ch. 16"
---

UX research uses **contextual inquiry** — watching customers use a product in their natural environment rather than in a lab — because it reliably reveals compensatory behaviors: dozens of clicks for a simple task, copy-pasting across screens, paper notes taped to a monitor. Developers who observe these workarounds are often dismayed; the friction was invisible from inside the codebase.

The same technique applies internally during [operational handover](operational-responsibility-transition.md). Developers watch how downstream work centers — operations teams, internal support desks, or on-call engineers — interact with the system to keep it running in production. What surfaces is not functional bugs but **operability gaps**: missing automation, opaque error messages, deployment steps that require tribal knowledge, or admin workflows that assume the operator already knows workarounds the developers never documented.

## What to Look For

- **Compensatory behaviors**: repeated manual steps, unofficial scripts, or "the way we've always done it" rituals that exist because the product makes the straightforward path unusable.
- **Non-functional requirements treated as afterthoughts**: deployability, manageability, and day-to-day operability — the properties covered by [Operability as a Design Property](operability-as-a-design-property.md) — often only become visible when someone who didn't write the code tries to operate it under real constraints.
- **Setup and routine-operation pain**: a weekly procedure that takes dozens of clicks, or an initial setup flow with hundreds of steps, signals that the incoming operator will inherit the same burden unless the product is redesigned or the handover documentation captures every workaround.

## Relationship to Other Handover Practices

Contextual inquiry complements, rather than replaces, written handover artifacts and [Live Knowledge Transfer Techniques](live-knowledge-transfer-techniques.md): observation catches the friction that nobody thought to mention in a walkthrough because "everyone just knows" the workaround. Findings from these sessions should feed directly into [runbook and playbook](runbook-checklist-design.md) gaps and into the criteria checked during [Launch vs. Handoff Readiness Reviews](launch-vs-handoff-readiness-reviews.md).
