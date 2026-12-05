---
type: concept
title: Portable API Names
description: >
  Avoid reserved language keywords and use conventional American-English names
  so generated clients remain interoperable across ecosystems.
sources:
  - title: "API Design Patterns"
    resource: "Geewax, ch. 3"
---

An API definition may permit a name such as `from` or `string` while a target
language treats it specially. Prefer domain-specific alternatives such as
`sender`, `recipient`, `payer`, or `payee`. Use conventional singular resource
names and correct plural collection paths rather than assuming every plural adds
`s`.

Documentation can be localized independently; keeping the wire vocabulary
portable reduces generated-client escaping and future language constraints.
