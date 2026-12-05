---
type: concept
title: Minimize Architectural Layers
description: >
  Add an indirection layer only when it owns a real responsibility because
  excess layers obscure control flow and invite mock-per-layer tests.
sources:
  - title: "Unit Testing Principles, Practices, and Patterns"
    resource: "Khorikov, ch. 8"
---

Layering carries cognitive and testing cost. A simple backend often needs only
an [explicit domain layer](explicit-domain-model-boundary.md), an application-
service layer, and infrastructure adapters. Additional pass-through layers make
operations harder to trace and encourage tests that verify each handoff rather
than meaningful behavior.

Keep a layer when it establishes a genuine policy or abstraction boundary;
remove it when it only forwards calls and generalizes no demonstrated need.
