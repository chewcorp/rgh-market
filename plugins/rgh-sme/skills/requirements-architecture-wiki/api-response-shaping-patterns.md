---
type: concept
title: API Response Shaping Patterns
description: >
  Per-operation patterns — wish list, wish template, conditional request,
  and request bundle — let clients reduce unnecessary data transfer at
  runtime when provider-side needs cannot be predicted in advance.
sources:
  - title: Patterns for API Design
    resource: "Patterns for API Design (Zimmermann, Stocker, Lübke, Zdun, Pautasso), ch. 3"
---

Unlike API-wide quality decisions, response-shaping patterns are chosen
**per operation** after analyzing individual client information needs.
Providers cannot design one operation shape for every client; these
patterns let clients specify at runtime what to send or receive:

- **Wish list** — client enumerates desired response fields; provider
  returns only those ("response shaping").
- **Wish template** — optional or Boolean parameters mirroring nested
  response structure; suited to deeply nested or repetitive data (GraphQL
  is characterized as an extreme declarative wish template).
- **Conditional request** — client supplies a cached fingerprint or
  version metadata; provider processes only if content changed, saving
  bandwidth on rarely-changing data.
- **Request bundle** — multiple independent requests in one message with
  identifiers, reducing round trips.

Combinations are possible (conditional request plus wish list, for
example) but add disproportionate complexity for marginal gain. Document
which pattern applies, security implications (wish lists can expose
sensitive fields or enable denial-of-service via huge element lists), and
the testing burden for special invocation cases. These patterns implement
[data parsimony](api-architecturally-significant-requirements.md) when
network transfer is the bottleneck.
