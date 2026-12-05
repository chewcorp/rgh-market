---
type: concept
title: Embedded Entity
description: >
  Include selected related-resource data inside a representation when most
  clients need it immediately and one snapshot is worth the larger payload.
sources:
  - title: "Patterns for API Design"
    resource: "Zimmermann et al., ch. 7"
---

Embedding removes follow-up calls and produces a self-contained snapshot. It is
most effective for homogeneous client use cases, bounded relationships, and
same-owner data frequently displayed together.

Review each relationship rather than recursively embedding the whole graph.
Payload size, privacy level, independent change velocity, and backward-
compatibility commitments compound at every nested level. Use a
[linked information holder](linked-information-holder.md) for data that is
optional, independently secured, or independently cached.
