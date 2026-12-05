---
type: concept
title: Ambiguity Tax
description: >
  The non-linear, exponential increase in autonomous agent hallucination and implementation divergence that occurs when specification clarity drops below an acceptable threshold.
sources:
  - title: "SDAD: Spec-Driven Agentic Development for the AI-Native SDLC"
    resource: "SDAD: Spec-Driven Agentic Development for the AI-Native SDLC (Vu Hung Nguyen, Thanh Nguyen), ch. 5"
  - title: "SDAD: Spec-Driven Agentic Development for the AI-Native SDLC"
    resource: "SDAD: Spec-Driven Agentic Development for the AI-Native SDLC (Vu Hung Nguyen, Thanh Nguyen), ch. 9"
---

When human engineers encounter an ambiguous requirement, they incur an incremental cost: pausing to ask clarifying questions, negotiating trade-offs, or relying on shared organizational context. Autonomous LLM agents, in contrast, do not ask unprompted questions; they fill requirements voids by fabricating plausible assumptions. This dynamic creates the **ambiguity tax**: a super-linear, exponential escalation in hallucination probability as specification clarity declines.

Empirically modeled as an exponential decay function $H(C) \approx \alpha \cdot e^{-\beta C}$ (where $C$ is specification clarity and $H(C)$ is expected hallucination rate), agent execution exhibits two distinct operational regimes:
- **Spec-Driven Safe Zone (Clarity $\ge$ 70%)** — when requirements, interfaces, and boundary conditions are explicitly defined with high [spec fidelity](spec-fidelity.md), hallucination rates remain suppressed and bounded, enabling safe [agentic linearism](agentic-linearism.md).
- **High Hallucination Zone (Clarity < 70%)** — as clarity falls below the threshold, hallucination probability escalates exponentially toward certainty. The agent generates syntactically valid but structurally incorrect code, propagating silent semantic errors across multiple files.

Because large context windows amplify the blast radius of unstated assumptions, avoiding the ambiguity tax requires enforcing a [quality gateway](quality-gateway.md) before dispatching autonomous synthesis: any requirement failing objective measurability or containing subjective adjectives must be escalated for formal disambiguation via [precision escalation triggers](precision-escalation-trigger.md).

Requirement discipline bifurcates outcomes at velocity. AI-assisted teams
document 3–5× velocity gains, but weak requirement discipline paired with
generation correlates with elevated structural debt — inflated cyclomatic
complexity, duplication, coverage degradation — while rigorous requirement
documentation compresses the velocity/quality trade-off without erasing
it. Formal specifications, automated verification gates, and human
sign-off systematically reduce the tension; they do not eliminate it.
