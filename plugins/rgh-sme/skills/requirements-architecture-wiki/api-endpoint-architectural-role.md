---
type: concept
title: API Endpoint Architectural Role
description: >
  Each API endpoint plays either a processing role (triggering provider-side
  actions) or an information-holder role (exposing domain data), and the
  choice must be documented per endpoint with its trade-offs.
sources:
  - title: Patterns for API Design
    resource: "Patterns for API Design (Zimmermann, Stocker, Lübke, Zdun, Pautasso), ch. 3, ch. 5"
---

Two questions drive endpoint design: which **architectural role** an
endpoint plays, and what **responsibility** each operation carries.
Architectural role is decided per endpoint; operation responsibility is
decided per operation. Documenting both in the API description supports
deployment reasoning — stateless reads and side-effect-free computations
scale and cache differently from state-changing operations.

The primary role choice is between:

- **Processing resource** — exposes operations that bundle application-level
  activities or commands, letting clients trigger provider-side actions.
- **Information holder resource** — represents a data-oriented entity with
  create/read/update/delete/search operations, hiding implementation while
  coordinating concurrent access to preserve integrity.

Simplistic granularity rules ("always coarse-grained" or "always
fine-grained") fail because [API architecturally significant
requirements](api-architecturally-significant-requirements.md) conflict:
expressiveness versus learnability, semantic interoperability, coupling
autonomy, and [chattiness](api-design-trade-off-dimensions.md). A truly
stateless processing resource is hard in practice (audit logging alone may
require state). Highly data-centric CRUD layouts can increase coupling if
they mirror backend structure without a mediating API layer.

Record the chosen role, the forces that ruled out the alternative, and
which [information holder data roles](api-information-holder-data-roles.md)
apply when an information holder is selected — see [pattern-language
documentation format](pattern-language-documentation-format.md) for how to
capture the decision outcome.
