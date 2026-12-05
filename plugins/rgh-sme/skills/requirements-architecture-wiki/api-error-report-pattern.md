---
type: concept
title: API Error Report Pattern
description: >
  Machine-readable error reports classify faults independently of
  underlying protocol stacks, helping clients and operators diagnose
  failures without leaking excessive internal detail.
sources:
  - title: Patterns for API Design
    resource: "Patterns for API Design (Zimmermann, Stocker, Lübke, Zdun, Pautasso), ch. 3"
---

When APIs span multiple protocols or platforms, relying solely on
transport-level status codes may be insufficient. An **error report**
replies with machine-readable fault codes plus textual descriptions for
developers, operators, or support staff — classifying whether the fault
originated with the client, the API implementation, or infrastructure.

Document error code taxonomy, which audiences each message targets, and
security constraints: elaborate errors aid debugging but can leak
internal structure or enable denial-of-service via verbose fault paths.
Internationalization of detailed messages adds maintenance cost.

Choosing error reports over bare protocol codes is a [documenting
trade-offs](documenting-trade-offs.md) decision favoring interoperability
and maintainability over minimal response size. Link error shapes to
[interface documentation](interface-documentation.md) and acceptance tests
so clients handle documented failure modes predictably.

For single-stack HTTP APIs, document whether HTTP status codes alone
suffice or a structured error body is always returned.
