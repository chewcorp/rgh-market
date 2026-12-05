---
type: concept
title: Wire Data Vocabulary
description: >
  Define message elements in a client-facing published language rather than
  exposing provider-internal data structures directly.
sources:
  - title: "Patterns for API Design"
    resource: "Zimmermann et al., ch. 3"
---

Map only the domain information clients need into dedicated wire elements.
Mirroring an entire persistence or object model enlarges the attack surface,
couples clients to internal change, and burdens consumers with irrelevant
processing choices.

The vocabulary is part of the long-lived API contract. Balance domain
recognizability against autonomy and evolve it deliberately with explicit
identifiers, links, and metadata rather than generic untyped key-value bags.
