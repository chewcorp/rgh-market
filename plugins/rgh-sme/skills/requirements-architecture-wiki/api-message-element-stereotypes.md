---
type: concept
title: API Message Element Stereotypes
description: >
  Within a message structure, each element plays a stereotyped role —
  data, metadata, identifier, or link — and documenting the stereotype
  clarifies coupling, security, and interoperability obligations.
sources:
  - title: Patterns for API Design
    resource: "Patterns for API Design (Zimmermann, Stocker, Lübke, Zdun, Pautasso), ch. 3"
---

[Parameter representation structure](api-parameter-representation-structure.md)
defines shape; **element stereotypes** define meaning:

- **Data element** — domain/application information exchanged without
  exposing provider-internal schemas wholesale; maps relevant parts of
  business logic. Fully mirroring internal entities is often expressive
  but increases coupling, attack surface, and evolution cost.
- **Metadata element** — enriches other elements (type, version,
  correlation IDs, security tokens) so receivers interpret content without
  hardcoded assumptions; must be populated consistently for interoperability.
- **ID element** — uniquely identifies endpoints, operations, or message
  parts across the API life cycle; choose global versus API-local schemes
  deliberately (UUIDs versus human-readable strings trade readability for
  stability and guess-resistance).
- **Link element** — a network-accessible ID pointing to other endpoints
  or operations; supports [referenced data
  representation](api-referenced-data-representation.md) without embedding.

Document which stereotype each element carries, whether identifiers are
remotely addressable, and security implications (non-guessable instance
IDs, minimal data exposure). Stereotypes connect message design to
[interface documentation](interface-documentation.md) and [requirements
traceability](requirements-traceability.md) — every exposed field should
trace to a client information need or operational requirement.
