---
type: concept
title: Null vs. Absent Wire Values
description: >
  An explicit null sets a field to null, while omission leaves it unchanged or
  represents a missing dynamic key.
sources:
  - title: "API Design Patterns"
    resource: "Geewax, ch. 8"
---

Dynamic maps have three states: a concrete value, explicit null, and no key.
Serialization and server code must preserve that distinction rather than using
helpers that collapse absence into null.

To delete a dynamic key, name its path in an explicit update mask while omitting
it from the body. The mismatch intentionally means remove, not set null.
