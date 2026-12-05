---
type: concept
title: Runtime Metadata Element
description: >
  Add wire metadata only when receivers need runtime context to interpret,
  control, or trace domain data correctly.
sources:
  - title: "Patterns for API Design"
    resource: "Zimmermann et al., ch. 6"
---

Metadata may carry control information such as filters and authorization,
aggregates such as page counts, or provenance such as timestamps, versions, and
request IDs. Define its meaning and type in the API description rather than
using generic string pairs that every client parses differently.

Metadata improves interoperability but enlarges messages and becomes another
shared contract. Keep optional convenience metadata nonessential where possible
and define a [freshness policy](metadata-freshness-policy.md) for mutable values.
