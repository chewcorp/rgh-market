---
type: concept
title: Resource Hierarchy Semantics
description: >
  Use parent-child resource hierarchy only when ownership, deletion, and access
  should cascade from one parent to its children.
sources:
  - title: "API Design Patterns"
    resource: "Geewax, ch. 4"
---

Hierarchy is stronger than reference. It says a child belongs to exactly one
parent, normally disappears with that parent, and normally inherits the
parent's access scope. Choose it by testing whether these cascading behaviors
match the domain, not because nested paths look organized.

A reusable object shared by several resources should remain a separate
cross-reference. Parent changes are usually suspect because they alter identity,
authorization, and lifecycle scope simultaneously.
