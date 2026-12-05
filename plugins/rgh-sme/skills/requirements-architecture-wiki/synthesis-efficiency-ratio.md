---
type: concept
title: Synthesis Efficiency Ratio
description: >
  The primary steering metric for specification quality in agentic delivery,
  measuring how compactly an intent document converts into working code
  without wasteful regeneration loops or hallucinated scaffolding.
sources:
  - title: "SDAD: Spec-Driven Agentic Development for the AI-Native SDLC"
    resource: "SDAD: Spec-Driven Agentic Development for the AI-Native SDLC (Vu Hung Nguyen, Thanh Nguyen), ch. 10"
---

While Scrum optimizes for velocity (cadence speed), agentic delivery
optimizes for fidelity — whether the machine faithfully instantiates
intent. The **Synthesis Efficiency Ratio (SER)** is the primary KPI for
the [Spec Architect](spec-architect-role.md): how compactly a
high-page-count Functional Requirements Document, as encoded intent,
converts into working code without wasteful agentic loop-back or
hallucinated scaffolding.

Two operational signals read off the ratio:

- **High SER** reflects deterministic, high-fidelity specifications
  leading to near-one-shot synthesis under
  [agentic linearism](agentic-linearism.md).
- **Low SER** reflects a heavy [ambiguity tax](ambiguity-tax.md): vague
  or underspecified requirements force agents into iterative
  trial-and-error, excessive token spend, and speculative guessing of
  latent architectural commitments.

SER ties directly to synthesis economics — tokenised cost and the repair
multiplier on rework — and pairs with two companion observables. The
**ambiguity tax** as a quantity is the delta between expected token
expenditure under a crisp, testable FRD and realized expenditure when
prose-heavy fragments force clarification prompts, retry loops, and
repair cycles. The **first-pass alignment rate** is the proportion of
requirements whose initial synthesis satisfies automated checks and
human acceptance criteria without material rework — the per-requirement
acceptance view of what SER measures in aggregate.

Metrics across eras are not commensurate: KLOC cannot convert into story
points or SER, because each era's indicators are tuned to its own
bottleneck — coding throughput, then iteration mechanics, now
specification fidelity and orchestration. Migrating measurement from
labor-tracking to intent-validation is the point; carrying old volume
proxies forward measures paint while the engine goes uninspected.
