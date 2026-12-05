---
type: concept
title: API Versioning and Evolution Decisions
description: >
  API evolution requires documented decisions on version identification,
  compatibility signaling, how many versions run concurrently, and whether
  experimental previews precede production commitments.
sources:
  - title: Patterns for API Design
    resource: "Patterns for API Design (Zimmermann, Stocker, Lübke, Zdun, Pautasso), ch. 3"
---

APIs must evolve while clients and providers follow different life cycles.
Breaking changes impose migration cost; the governing rules belong in
architecture documentation, not implicit team practice. Three decision
clusters apply at API level:

**Version identification** — whether and how clients learn the API
capability set. A **version identifier** in the API description and
exchanged messages (endpoint address, header, or payload metadata) lets
clients reject unknown versions and providers trace dependencies. **Semantic
versioning** (major.minor.patch) signals compatibility impact but can
tempt supporting too many parallel versions — governance effort must be
weighed.

**Commissioning and decommissioning strategy** — how new versions appear
and old ones retire:

- **Limited lifetime guarantee** — fixed support window with expiration
  dates; balances client planning with bounded provider maintenance.
- **Aggressive obsolescence** — early announced removal; minimizes
  provider cost, forces client migration, reflects strong-provider market
  dynamics.
- **Two in production** — exactly two incompatible versions concurrently,
  rolling forward; allows rollback if a new version fails.

**Experimental preview** — optional best-effort access with no stability
commitment, gatherable before graduating to a supported version; can layer
on any commissioning strategy.

Document the chosen combination, where version metadata appears, client
notification obligations, and how [interface evolution](interface-evolution.md)
principles (deprecation, versioning, extension) map to the operational
strategy. See [API architecturally significant
requirements](api-architecturally-significant-requirements.md) for
evolvability as a managerial quality.
