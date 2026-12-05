---
type: concept
title: Read-Your-Writes Standard Methods
description: >
  Make a successfully created resource immediately available to subsequent
  standard operations.
sources:
  - title: "API Design Patterns"
    resource: "JJ Geewax, ch. 7"
---

Once create reports success, get, list, update, and delete should observe the
new resource. Eventual visibility violates the ordinary promise of a standard
create operation even when the storage system itself is eventually consistent.

If completion cannot provide this visibility, expose the work as a custom
import-style method or return an operation whose completion represents the
point at which the resource becomes usable.
