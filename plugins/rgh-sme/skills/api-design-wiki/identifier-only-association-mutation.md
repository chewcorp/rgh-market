---
type: concept
title: Identifier-Only Association Mutation
description: >
  Add and remove relationship requests should carry only the managing parent and
  associated resource identifier.
sources:
  - title: "API Design Patterns"
    resource: "Geewax, ch. 15"
---

Accepting the full associated resource suggests that one operation can both
update it and establish membership. Keep responsibilities separate: association
mutation changes only the relationship and refers to the existing member by ID.

This shape works with [custom add/remove methods](add-remove-association-methods.md)
and preserves the associated resource's independent update contract.
