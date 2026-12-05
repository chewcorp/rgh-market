---
type: concept
title: Standard Method Uniformity
description: >
  Keep each standard resource operation semantically identical across every
  resource that supports it.
sources:
  - title: "API Design Patterns"
    resource: "JJ Geewax, ch. 7"
---

Get, list, create, update, delete, and replace form a reusable interaction
vocabulary. Their value comes from preserving the same request shape,
response shape, consistency expectations, and failure semantics across
resources. Consumers should need to learn the resources, not relearn what
`Create` or `Update` means each time.

Omit a standard method when it is conceptually inapplicable. When it applies
but a particular resource instance forbids it, expose the operation and return
an authorization-style failure rather than pretending the route or resource
does not exist.
