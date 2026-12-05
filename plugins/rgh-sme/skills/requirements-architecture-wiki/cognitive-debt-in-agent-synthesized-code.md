---
type: concept
title: Cognitive Debt in Agent-Synthesized Code
description: >
  Behaviorally correct generated code no human understands well enough
  to modify by hand, whose repair cost is bounded by specification
  revision plus re-synthesis rather than by code archaeology.
sources:
  - title: "SDAD: Spec-Driven Agentic Development for the AI-Native SDLC"
    resource: "SDAD: Spec-Driven Agentic Development for the AI-Native SDLC (Vu Hung Nguyen, Thanh Nguyen), ch. 11"
---

Classical Mean Time to Repair is bounded by developer cognitive latency
— reading, navigating, and diagnosing opaque human-written code. Under
agentic delivery the constraint becomes elapsed time for accountable
owners to revise the formal specification and complete automated
synthesis and multi-agent verification passes. The code can be formally
correct, passing generated suites and verification reports, yet
incomprehensible to the humans on call — and under operational pressure,
engineers cannot safely triage systems whose rationale lives only in
machine-readable contracts rather than idiomatic comments or mental
models.

**Cognitive debt** names the shadow liability: behaviorally correct,
agent-authored regions no maintainer understands well enough to modify
manually without re-deriving intent from tests and specifications. Two
operational consequences follow. First, onboarding and incident response
must shift from codebase literacy to specification literacy, backed by
specification-archaeology tooling that reconstructs intent from legacy
or synthesised code for auditability and compliance. Second, the
operative latency metric becomes **spec-to-product latency**: wall time
from an approved business change request to a merged, released artifact
strictly aligned with the revised specification.

The governance implication is that the formal specification must be
maintained as the primary ground truth, not as a stale preamble to the
"real" code. Labour eliminated from manual coding reappears as
governance, incident ownership, and specification curation — budget it,
or token-spend accounting will declare victory while comprehension
quietly defaults. Track volume governance through [autonomy
telemetry](agentic-autonomy-telemetry.md); treat this note's debt as
the bill that telemetry predicts.
