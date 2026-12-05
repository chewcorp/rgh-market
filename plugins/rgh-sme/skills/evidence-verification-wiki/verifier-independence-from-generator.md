---
type: concept
title: Verifier Independence from Generator
description: >
  Release authority must sit outside the model family or process that authored
  the artifact and its tests, or verification degenerates into self-approval.
sources:
  - title: "SDAD: Spec-Driven Agentic Development for the AI-Native SDLC"
    resource: "SDAD: Spec-Driven Agentic Development for the AI-Native SDLC (Nguyen, Nguyen), ch. 8"
  - title: "Software Architecture in Practice, 4th Edition"
    resource: "Software Architecture in Practice, 4th Edition (Bass, Clements, Kazman), ch. 21"
---

# Verifier Independence from Generator

A test suite written by the same model family that wrote the code it checks
shares its blind spots: whatever misunderstanding produced the defect also
shapes the test that was supposed to catch it. Approval by the generator, of
the generator, is circular sourcing applied to verification — the failure mode
where evidence traces back to the claim it supposedly supports.

The pragmatic rule: teams may accelerate authoring and maintenance with
assistants, but **release authority stays outside the model family that
authored or repaired the tests**, unless explicit redundancy is architected
into the gate — independent agents with genuinely different failure modes,
deterministic property checks no model can negotiate with, or human sign-off
that cannot be delegated to synthesis agents.

Human merge and release authority is the backstop, not a courtesy: an
accountable reviewer signs off after verification gates pass, and production
proximity demands immutable audit trails of what agents did. The same
independence logic governs non-AI review — a reviewer who co-authored the
change is not an independent check on it — but automation makes the violation
cheaper to commit at scale, so the rule must be structural (enforced by the
pipeline) rather than advisory. See [spec fidelity gate](spec-fidelity-gate.md)
for what the independent gate checks the specification against.

## Outside Evaluators Surface Normalized Problems
Independence is a spectrum, not a binary: evaluators from outside the project,
business unit, or company are more objective, less afraid to surface sensitive
or culturally normalized problems ("we have always done it that way"), and are
often recruited for specialized expertise the team lacks. Managers observably
weight outsider-surfaced problems more heavily than identical complaints raised
internally for months — an unfair dynamic, but a real one a verification
strategy can exploit by routing sensitive findings through outside voices.
Outside evaluation costs more, so it is usually reserved for complete designs,
with cheaper internal peer review covering increments in between.
