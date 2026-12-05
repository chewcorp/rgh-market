---
type: concept
title: Agentic Linearism
description: >
  An execution dynamic where autonomous software agents achieve maximum synthesis correctness through uninterrupted, one-shot passes against complete specifications rather than mid-flight conversational course corrections.
sources:
  - title: "SDAD: Spec-Driven Agentic Development for the AI-Native SDLC"
    resource: "SDAD: Spec-Driven Agentic Development for the AI-Native SDLC (Vu Hung Nguyen, Thanh Nguyen), ch. 6"
---

Human developers thrive on interactive, exploratory feedback loops: building a small piece, trying it out, asking clarifying questions, and course-correcting based on what they discover. In contrast, autonomous agent pipelines exhibit **agentic linearism**: they achieve peak efficiency, architectural coherence, and implementation correctness when executing a continuous, uninterrupted synthesis pass against a complete, unambiguous specification.

When requirements shift mid-flight or prompts introduce piecemeal corrections during an ongoing multi-file generation task, LLM agents suffer from context fragmentation. Intermediate context accumulates contradictory instructions, superseded function signatures, and partial refactorings, rapidly degrading output quality.

To optimize agentic linearism:
- **Rehabilitate the requirements freeze** — the classical waterfall concept of a "requirements freeze" returns not as bureaucratic gatekeeping, but as a technical optimization for the synthesis stage. The requirements specification is frozen for the duration of the automated generation pass.
- **Isolate feedback to post-verification loops** — rather than intervening mid-synthesis, humans and automated evaluation gates inspect the final generated increment against formal [spec fidelity](spec-fidelity.md) criteria. If the output fails verification, adjustments are made by updating the upstream specification or test harnesses, followed by a clean re-synthesis pass.

This operational dynamic reinforces [BDUF in agentic engineering](bduf-in-agentic-engineering.md), requiring the [Spec Architect](spec-architect-role.md) to ensure completeness prior to dispatching autonomous synthesis.
