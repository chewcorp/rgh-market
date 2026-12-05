---
type: concept
title: Unpredictable Identifiers Are Not Authorization
description: >
  Hard-to-guess resource IDs reduce enumeration but never replace authorization
  on the identified object.
sources:
  - title: "Patterns for API Design"
    resource: "Zimmermann et al., ch. 6"
---

Use a suitable random identifier when confidentiality and distributed
uniqueness justify it, but check the caller's permission on every operation.
UUID variants differ: timestamp- or hardware-derived IDs may be predictable and
must not be treated as bearer capabilities.

Include identifier design in threat analysis while keeping the wire contract
clear about format and [uniqueness scope](identifier-uniqueness-scope.md).
