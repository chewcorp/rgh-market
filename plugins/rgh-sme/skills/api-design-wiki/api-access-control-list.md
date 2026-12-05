---
type: concept
title: API Access Control List
description: >
  Ordered permit/deny entries with an explicit default that gate API access and tiered rate limits by client identity.
sources:
  - title: "The Practice of Cloud System Administration"
    resource: "The Practice of Cloud System Administration (Limoncelli, Chalup, Hogan), ch. 2"
---

An API access control list decides, per client identity, whether a request is permitted, denied, or rate-limited — the published governance layer on top of [rate limits](rate-limit.md).

Use explicit vocabulary: a whitelist is default-closed (only listed clients allowed); a blacklist is default-open (everyone allowed except listed clients). More expressive lists are ordered permit/deny entries with a declared default of fail-open or fail-closed for unlisted clients, so there is no ambiguity about what happens to a client nobody thought to name.

Carry differentiated quotas in the same entries: distinct QPS allowances per tier (for example unlimited for premium, moderate for paid, low or none for free), as defined in the [rate-limit contract](rate-limit-contract.md).

Ground entries in a client identity strong enough for the contract's stakes. IP-based identity is weak and spoofable; PKI or certificate-based identity resolved to product or service groups (not individual end users) gives entries a stable subject. Identification itself travels as an [API key as message element](api-key-as-message-element.md); proof strength is covered by [request authentication requirements](request-authentication-requirements.md).

Negotiate quota as part of capacity planning, and grant un-negotiated clients an automatic low rate rather than zero — casual experimentation works without per-team negotiation overhead, while production traffic must still agree its allowance up front.
