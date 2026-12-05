---
type: concept
title: API Pagination Decision
description: >
  When responses contain many same-structured records and clients need
  only a subset at a time, pagination documents how data is chunked,
  navigated, and bounded for performance and security.
sources:
  - title: Patterns for API Design
    resource: "Patterns for API Design (Zimmermann, Stocker, Lübke, Zdun, Pautasso), ch. 3"
---

Pagination applies when a response structure holds many repetitive records
and the client task needs only a portion at a time — a common case for
[master data holder](api-information-holder-data-roles.md) [retrieval
operations](api-operation-responsibility-patterns.md). The decision
documents chunk size strategy (index/page, offset-based, cursor-based, or
time-based), how total and remaining counts are communicated, optional
filtering, and how the client obtains the next chunk.

Forces to record in the [architectural decision
record](architectural-decision-capture.md): memory on client and provider,
network capacity, parsing cost of text formats versus binary alternatives,
nonlinear transfer cost as messages exceed packet sizes, and denial-of-service
risk from unbounded large retrievals. Pagination trades implementation
complexity for [data parsimony](api-architecturally-significant-requirements.md)
— clients receive only what they need now rather than downloading entire
datasets upfront.

Precondition: the underlying parameter structure (flat or nested) is already
chosen; pagination sits on top of that representation decision.
