---
type: concept
title: API Context Representation
description: >
  Context representation groups security, identity, and conversation
  metadata in the message payload rather than protocol headers when
  interoperability and end-to-end context survival matter more than
  header convenience.
sources:
  - title: Patterns for API Design
    resource: "Patterns for API Design (Zimmermann, Stocker, Lübke, Zdun, Pautasso), ch. 3"
---

Some requests need context beyond domain data: location, user identity,
[API client authentication](api-client-authentication-decision.md) tokens,
or [response shaping](api-response-shaping-patterns.md) preferences.
Default practice uses protocol headers; **context representation** places
grouped [metadata elements](api-message-element-stereotypes.md) in the
payload for protocol and platform independence.

Document when context travels in-body versus in headers, how global
conversation context differs from per-request local context, and how
intermediaries (proxies, API gateways) might strip header-based context
that payload-embedded context survives. End-to-end security and auditing
often require tokens and correlation data to reach the final handler
undisturbed — a force favoring explicit context representation despite
extra design and test effort.

This decision pairs with [API error report pattern](api-error-report-pattern.md)
and backend-integration APIs crossing technology boundaries where header
semantics differ across hops.
