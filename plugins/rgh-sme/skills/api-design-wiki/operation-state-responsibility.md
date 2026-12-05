---
type: concept
title: Operation State Responsibility
description: >
  Classify each operation by how it reads or changes provider state before
  selecting its wire contract.
sources:
  - title: "Patterns for API Design"
    resource: "Zimmermann et al., ch. 3"
---

An operation may create state from input, retrieve information from current
state, transition current state using input, or compute a result without side
effects. The classification exposes distinct concerns: creation must tolerate
duplicates and ordering; retrieval must handle volume and veracity; transition
must validate concurrency and legal state changes; computation should be
reproducible and workload-managed.

Document the responsibility independently of whether the containing endpoint
is processing-oriented or information-oriented.
