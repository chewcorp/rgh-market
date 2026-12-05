---
type: concept
title: Phase Latency Compression
description: >
  AI acceleration preserves the sequential phases and governance gates of the software lifecycle while compressing execution latency within each phase, inverting the historical economic pressure to bypass specification.
sources:
  - title: "SDAD: Spec-Driven Agentic Development for the AI-Native SDLC"
    resource: "SDAD: Spec-Driven Agentic Development for the AI-Native SDLC (Vu Hung Nguyen, Thanh Nguyen), ch. 3"
---

The classical Waterfall lifecycle (Royce's cascade) established sequential phases — Software Requirements Specification (SRS), High-Level and Low-Level Design (HLD/LLD), Coding, and Testing — to maintain governance, auditability, and clear accountability. However, manual implementation across these phases historically imposed intolerable delays (multi-month latency per terrace), prompting teams to bypass stale documents and "smuggle change only at the code layer."

AI acceleration does not abandon phase sequence or eliminate governance gates. Instead, it achieves **phase latency compression**: frontier models collapse the elapsed duration *inside* each individual terrace through rapid drafting, interface synthesis, and automated consistency verification:
- **Requirements terrace** — agents ingest interview transcripts, summarize stakeholder goals, detect semantic contradictions, and draft structured SRS sections, leaving human architects accountable for final sign-off.
- **Design terrace** — models synthesize architectural options, component interfaces, API contracts, and trade-off notes directly from upstream requirement identifiers.
- **Construction & testing terraces** — autonomous agents generate multi-file code and artifact-aligned test oracles rigorously bound by design documents.

This collapse in intra-phase latency causes a fundamental economic inversion: because code synthesis becomes drastically cheaper than requirements clarification, teams can rerun upstream specification refinements earlier and in smaller batches. Strict phase gates (e.g., "SRS signed," "all P1 design risks mitigated") and bidirectional [requirements traceability](requirements-traceability.md) provide the deterministic context bounds that keep large-context agents aligned, reinforcing [BDUF in agentic engineering](bduf-in-agentic-engineering.md) without sacrificing delivery velocity.
