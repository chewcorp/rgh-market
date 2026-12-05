---
type: concept
title: Human- and Machine-Readable API Contract
description: >
  Pair a machine-validatable interface definition with human semantic guidance
  so tooling and developers share one contract.
sources:
  - title: "Patterns for API Design"
    resource: "Zimmermann et al., ch. 9"
---

OpenAPI or an equivalent formal description supports validation, generated
views, test data, and client tooling. Human documentation explains domain
meaning, usage sequences, examples, and operational expectations that syntax
alone cannot express.

Generate derivative documentation from one authoritative source where possible
and test examples against the live schema to prevent drift.
