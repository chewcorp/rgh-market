---
type: concept
title: API Rate Limit and Pricing Governance
description: >
  Rate limits and pricing plans document how API consumption is bounded
  and monetized — preventing abuse, enabling fair sharing, and supporting
  business models that fund provider operations.
sources:
  - title: Patterns for API Design
    resource: "Patterns for API Design (Zimmermann, Stocker, Lübke, Zdun, Pautasso), ch. 3"
---

When [client authentication](api-client-authentication-decision.md)
identifies callers, governance can tie usage to limits and billing:

- **Rate limit** — caps requests per time period to prevent a few clients
  from degrading service for others; documents the limit, enforcement
  behavior, and how clients learn current consumption. May be omitted for
  in-house or fully trusted partner APIs.
- **Pricing plan** — meters consumption and assigns a billing scheme
  (usage-based, subscription, freemium variants); requires adequate meter
  granularity and protection of sensitive billing records. Alternative:
  explicitly document that the API is free and funded elsewhere.

Document whether limits differ by client group, how exceeding a limit is
reported (see [API error report pattern](api-error-report-pattern.md)),
and the economic rationale when no metering is applied. Rate limits support
[API architecturally significant requirements](api-architecturally-significant-requirements.md)
for reliability and performance under load; pricing plans connect the API
contract to business constraints that shape what quality levels are
sustainable to guarantee.
