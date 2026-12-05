---
type: concept
title: Add/Remove Association Methods
description: >
  Manage a metadata-free many-to-many relationship with custom add and remove
  methods instead of exposing each association as a resource.
sources:
  - title: "API Design Patterns"
    resource: "Geewax, ch. 15"
---

Use this lighter contract when clients care only whether two resources are
associated. Attach `Add<Manager><Member>` and `Remove<Manager><Member>` to one
chosen managing side, while hiding the relationship record itself.

If the relationship needs role, creation time, status, or its own lifecycle,
promote it to an association resource instead. The simplified pattern cannot
grow metadata compatibly without changing its model.
