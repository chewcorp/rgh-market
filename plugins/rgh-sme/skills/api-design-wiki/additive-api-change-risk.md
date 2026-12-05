---
type: concept
title: Additive API Change Risk
description: >
  New fields, resources, and methods can break clients through capacity limits,
  enumeration assumptions, or new lifecycle dependencies.
sources:
  - title: "API Design Patterns"
    resource: "Geewax, ch. 24"
---

Adding a field can overflow fixed-memory clients or enlarge every list item. A
new resource can be silently omitted by backup or enumeration tools. A new child
that must be removed before its parent changes deletion semantics for clients
that never asked to use it.

Do not label a change compatible solely because old fields remain. Ensure old
clients can stay ignorant of additions under the
[published compatibility policy](explicit-api-compatibility-policy.md).
