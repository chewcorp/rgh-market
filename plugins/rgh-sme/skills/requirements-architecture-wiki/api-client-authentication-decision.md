---
type: concept
title: API Client Authentication Decision
description: >
  Document whether and how API clients are identified and authenticated —
  from no auth through API keys to full OAuth — because QoS guarantees
  and commercial models depend on knowing who is calling.
sources:
  - title: Patterns for API Design
    resource: "Patterns for API Design (Zimmermann, Stocker, Lübke, Zdun, Pautasso), ch. 3"
---

API quality governance starts with **client identification** (who is
calling) and **authentication** (proving claimed identity), which underpin
authorization and fair resource allocation. Document the decision per API
or client group:

- **None** — acceptable for nonproduction APIs, tightly controlled
  networks, or public APIs with low abuse risk and few clients.
- **API key** — unique token per client for identification; alone
  insufficient when high security is required; can combine with a secret
  for signed requests proving integrity.
- **Full protocols** (OAuth 2.0, Kerberos, etc.) — higher security and
  authorization features at greater UX and infrastructure cost.

Record required security level, credential-management burden, performance
overhead, and whether keys decouple API access from broader account
administration. This decision gates [API rate limit and pricing
governance](api-rate-limit-and-pricing-governance.md) and any [SLA as
documented contract](api-sla-as-documented-contract.md) tied to subscription
tier — anonymous clients cannot receive differentiated guarantees.

See [API visibility decision](api-visibility-decision.md) for who is
permitted to integrate at all.
