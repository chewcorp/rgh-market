---
type: concept
title: Server-Side List Filtering
description: >
  A standard list request should accept selection criteria so clients do not
  fetch every page merely to discard nonmatching resources.
sources:
  - title: "API Design Patterns"
    resource: "Geewax, ch. 22"
---

Add a `filter` field alongside pagination fields on collection-list requests.
The server evaluates the criteria before pagination and returns only matching
resources, avoiding full transfer and client iteration even when no match
exists.

Filtering costs server compute but usually reduces total infrastructure and
client cost once collections can grow beyond a small bounded size. Define one
filter contract that remains safe when reused by destructive operations, which
requires [strict validation](strict-filter-validation.md).
