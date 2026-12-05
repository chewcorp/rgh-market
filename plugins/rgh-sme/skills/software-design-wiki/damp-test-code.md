---
type: concept
title: DAMP Test Code
description: >
  Test code should favor descriptive, self-contained phrases over aggressive
  deduplication when indirection would obscure behavior.
sources:
  - title: "Software Engineering at Google"
    resource: "Winters, Manshreck, and Wright, ch. 14"
---

Tests have no practical test suite of their own, so readers need to verify them
at a glance. Some duplicated literals and setup are preferable to a DRY helper
chain that hides which values produce the result. The goal is DAMP—Descriptive
And Meaningful Phrases—not duplication for its own sake.

Extract shared code when it removes irrelevant detail, not merely repeated text.
Use builders or helpers with defaults so each test states the values it cares
about, maintaining [complete and concise tests](complete-and-concise-tests.md).
Treat widely shared test infrastructure more like production code and test it
independently.
