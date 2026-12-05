---
type: concept
title: Agentic Autonomy Telemetry
description: >
  Three delivery indicators — autonomy rate, manual touchpoints, and
  verification latency — that keep generated-code volume auditable by
  pairing it with specification-first governance.
sources:
  - title: "SDAD: Spec-Driven Agentic Development for the AI-Native SDLC"
    resource: "SDAD: Spec-Driven Agentic Development for the AI-Native SDLC (Vu Hung Nguyen, Thanh Nguyen), ch. 11"
---

The **Agentic Autonomy Rate (AAR)** — agent-generated lines over total
merged lines — quantifies how much of the merged codebase governed
agents synthesized versus bespoke human typing, with high-autonomy
regimes targeting above 95%. Unlike unstructured conversational "vibe
coding," AAR is an auditable telemetry metric strictly paired with
formal verification gates and human touchpoints, never an excuse to
bypass specification-first governance.

Two companion indicators keep the ratio honest:

- **Human touchpoints** — manual edits after synthesis per merge
  window, driven toward zero with corrections applied upstream. Defects
  are fixed by amending specification logic and re-synthesizing,
  preserving the single source of truth rather than forking it with
  direct patches.
- **Verification latency** — wall time for multi-agent audit and CI
  evidence to clear, targeted at minutes rather than days.

Cost-per-implementation completes the picture by combining billed token
consumption with accountable Spec Architect and gatekeeper time —
tracking tokens alone under-budgets ownership. When faults stem from
intent drift rather than isolated bugs, the economic question is the
**re-synthesis return**: regenerating a whole module from an updated
formal specification versus manual patch-oriented repair. High AAR with
low touchpoints and minute-scale verification is the signature of a
specification that deserves its autonomy; high AAR without those
companions is just ungoverned generation. The failure mode this
telemetry guards against accumulates as [cognitive
debt](cognitive-debt-in-agent-synthesized-code.md).
