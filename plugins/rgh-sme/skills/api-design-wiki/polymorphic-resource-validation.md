---
type: concept
title: Polymorphic Resource Validation
description: >
  Validate required fields and value rules according to the declared subtype.
sources:
  - title: "API Design Patterns"
    resource: "Geewax, ch. 16"
---

The same field may have different constraints by subtype, such as arbitrary text
versus a valid media URI. Reject missing or malformed data required by the
selected discriminator. Irrelevant extra fields can follow the API's normal
unknown-field policy, but must never affect stored semantics accidentally.

Keep subtype rules co-located with the
[discriminator](polymorphic-type-discriminator.md) and payload union so clients
can predict which combinations are valid.
