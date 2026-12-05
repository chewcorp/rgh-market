---
type: concept
title: Linked Information Holder
description: >
  Represent related data with a typed link to another retrievable resource when
  clients benefit from smaller payloads and independent access.
sources:
  - title: "Patterns for API Design"
    resource: "Zimmermann et al., ch. 7"
---

A link lets clients fetch only the relationships they need, cache entities by
their own change velocity, and apply finer authorization at the target endpoint.
Document link relation, target meaning, cardinality, and default retrieval
operation.

The tradeoff is additional requests, client coordination, and possible broken
links. Clients should tolerate redirects and missing targets under the API's
[cross-reference policy](dangling-cross-reference.md).
