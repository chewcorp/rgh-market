---
type: concept
title: API Operation Responsibility Patterns
description: >
  Each API operation has read-write characteristics — state creation,
  retrieval, state transition, or side-effect-free computation — and
  documenting which pattern applies clarifies consistency and coupling
  obligations.
sources:
  - title: Patterns for API Design
    resource: "Patterns for API Design (Zimmermann, Stocker, Lübke, Zdun, Pautasso), ch. 3"
---

Operation responsibility is assigned per API operation on either a
[processing resource or information holder
resource](api-endpoint-architectural-role.md). Four patterns cover the
read-write spectrum:

- **State creation operation** — write-only reporting that something
  happened (client-reported incidents); provider may read internal state
  for duplicate checks but not client-visible state. Consistency and
  ordering of out-of-order or duplicated messages must be documented.
- **Retrieval operation** — read-only fetch, often with search, filter,
  and formatting; may aggregate data before transfer. More data returned
  means higher coupling and larger messages.
- **State transition operation** — combines client input with current
  provider state to produce new state; covers updates, deletions, and
  advancing long-running processes. Valid transitions should be modeled
  and validated at runtime.
- **Computation function** — side-effect-free remote calculation from
  input; often requires reproducibility and workload management for
  expensive calls.

Assigning all four on one endpoint maximizes automation for diverse
clients but requires explicit coordination for concurrent access and risks
[chatty APIs](api-design-trade-off-dimensions.md) if operations are too
fine-grained. Record each operation's pattern, whether it reads or writes
provider-visible state, and the consistency guarantees clients can rely
on — this is the operational half of [interface
documentation](interface-documentation.md) for APIs.
