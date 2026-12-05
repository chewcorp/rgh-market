---
type: concept
title: Security Constrained Specification
description: >
  Security constraints, threat models, and abuse requirements written as
  first-class fields of the formal specification, so synthesis swarms
  cannot propagate flaws the spec never forbade.
sources:
  - title: "SDAD: Spec-Driven Agentic Development for the AI-Native SDLC"
    resource: "SDAD: Spec-Driven Agentic Development for the AI-Native SDLC (Vu Hung Nguyen, Thanh Nguyen), ch. 13"
---

Autonomous multi-file synthesis expands the attack surface and
amplifies specification flaws: one ambiguous or malicious directive can
propagate a hallucinated authentication bypass across an entire
microservice fleet within minutes. Post-hoc security tickets cannot
catch what synthesis has already rendered everywhere, so constraints
must be specified before generation, not reviewed after it.

Four principles govern security at synthesis scale, stated here from
the requirements side — the verification and execution halves belong to
their owning domains:

1. **Specification-level security review** — constraints, threat
   models, and abuse requirements are first-class fields of the formal
   specification, reviewed with the same rigor as functional behavior.
   A requirement without its abuse cases is incomplete in exactly the
   sense the [quality gateway](quality-gateway.md) already checks for
   missing [fit criteria](fit-criterion.md).
2. **Independent verification agents** — adversarial review runs on
   agents strictly separated from synthesis agents, with release
   authority never granted to the model family that authored or
   self-healed the code and tests without cross-model redundancy.
3. **Sandboxed execution** — synthesis environments enforce minimal
   privilege, strict egress constraints, and auditable logging of every
   tool invocation.
4. **Cryptographic provenance tracking** — merged artifacts link to
   specification revisions, model routing choices, and gate outcomes,
   per the [provenance log](synthesis-provenance-log.md), so
   high-iteration repair loops and agent handoffs never obscure
   causality during forensics.

Accountability closes the set: when synthesised software fails, legal
and audit frameworks require named humans owning the specification,
the gate policies, and the merge decisions. Document those owners in
the specification record itself — "the agent decided" is not an
accountable owner.
