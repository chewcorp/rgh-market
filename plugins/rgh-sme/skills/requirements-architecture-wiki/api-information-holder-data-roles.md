---
type: concept
title: API Information Holder Data Roles
description: >
  Information-holder endpoints are further classified by data lifetime and
  mutability — operational, master, or reference data holders, plus link
  lookup and data transfer variants — each with distinct documentation
  obligations for consistency and coupling.
sources:
  - title: Patterns for API Design
    resource: "Patterns for API Design (Zimmermann, Stocker, Lübke, Zdun, Pautasso), ch. 3, ch. 5"
---

When an endpoint is an [information holder
resource](api-endpoint-architectural-role.md), refine its role by the kind
of data it exposes:

- **Operational data** — short-lived transactional records (orders,
  shipments) with many outgoing relationships; needs fast, frequent CRUD,
  transactional isolation, and de-duplication of retried requests.
- **Master data** — long-lived parties and things (customers, products)
  widely referenced across the organization; changes are infrequent but
  consistency and reference integrity matter; deletions are modeled as
  soft-delete or archived states to preserve audit trails.
- **Reference data** — inert shared codes (country codes, status enums);
  read-only for clients, centralized to ensure consistency, and heavily
  cacheable.

Corresponding holder roles document which operations are permitted and
what quality goals apply (speed versus consistency versus immutability).
Naive CRUD-per-field layouts for operational or master data quickly lead
to chatty, tightly coupled interfaces; resource identification should start
from well-scoped domain aggregates, business capabilities, or [bounded
contexts](bounded-context.md), aiming for a rich domain model rather than
an anemic one mirrored one-to-one in the contract.

Two supporting holder patterns address indirection and asynchronous
exchange:

- **Link lookup resource** — returns current network addresses (as link
  elements) for referenced endpoints, decoupling clients from brittle
  hard-coded URLs and enabling dynamic hypermedia controls (HATEOAS).
- **Data transfer resource** — a shared storage endpoint or blackboard
  with create and retrieve operations, allowing participants to exchange
  data asynchronously without simultaneous availability or direct
  connectivity, structured as relay (point-to-point), published (one-to-many),
  or conversation (multi-party shared workspace) variants.

Document which data classification applies, whether CRUD granularity
matches aggregate boundaries, and the coupling implications of exposing
consolidated master-data views (single point of failure or bottleneck
versus cross-system consistency).
