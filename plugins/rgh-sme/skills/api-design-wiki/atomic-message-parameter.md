---
type: concept
title: Atomic Message Parameter
description: >
  Use one named primitive or binary value when a message exchanges a single
  unstructured datum.
sources:
  - title: "Patterns for API Design"
    resource: "Zimmermann et al., chs. 3–4"
---

Choose the exchange format's basic type and document the parameter's name,
cardinality, and optionality. Atomic representation minimizes serialization,
documentation, and security-level decisions, making it appropriate for a
frequent sensor reading or similarly narrow contract.

Do not inflate a scalar into a resource-shaped object without a demonstrated
need for related fields or metadata. When several scalars form one cohesive
concept, use an [atomic parameter list](atomic-parameter-list.md).

Document units, permitted range, encoding, and examples when the primitive type
does not convey them. Avoid tunneling compound data through an opaque string
unless the contract defines and validates that internal syntax explicitly.
