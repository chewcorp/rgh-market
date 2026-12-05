---
type: concept
title: API Parameter Representation Structure
description: >
  API message bodies choose among atomic parameters, parameter lists,
  trees, and forests — a structural decision that must be documented
  recursively for nested data and weighed against coupling and performance.
sources:
  - title: Patterns for API Design
    resource: "Patterns for API Design (Zimmermann, Stocker, Lübke, Zdun, Pautasso), ch. 3"
---

Beyond endpoints and operations, API contracts document **how data is
structured in messages**. Four composable patterns cover most cases:

- **Atomic parameter** — single unstructured value (string, number,
  boolean, binary).
- **Atomic parameter list** — related simple elements grouped by position
  or key.
- **Parameter tree** — hierarchical containment with a root and named
  child nodes; always applicable but may feel forced for unrelated data.
- **Parameter forest** — multiple trees as one payload.

The structure decision applies recursively: tree leaves are atomic
parameters; forests combine trees. Forces to document in [architectural
decision capture](architectural-decision-capture.md): domain-model fit
versus exposing only what receivers need, metadata that may argue for
separate top-level trees, bandwidth and parsing cost, [format autonomy
coupling](api-architecturally-significant-requirements.md), security and
privacy (different sensitivity levels may force splitting messages), and
evolution flexibility versus contract stability.

See [API message element stereotypes](api-message-element-stereotypes.md)
for what individual elements mean once structure is chosen, and
[API pagination decision](api-pagination-decision.md) when trees or forests
carry large repetitive record sets.
