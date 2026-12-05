---
type: concept
title: Strategic Functional Architecture
description: >
  Apply functional core/shell separation where decision complexity and system
  importance justify its extra code and possible I/O cost.
sources:
  - title: "Unit Testing Principles, Practices, and Patterns"
    resource: "Khorikov, ch. 6"
---

Functional separation adds value objects, persisters, and orchestration code,
and may require gathering more external data before decisions begin. These
costs can outweigh the testability benefit in a small or short-lived feature.

Use the pattern strategically around important, complex decisions. Mixed
object-oriented designs with output-based, state-based, and a small amount of
communication testing are acceptable; purity is a means to improve
[test net value](test-net-value.md), not an end state to maximize.
