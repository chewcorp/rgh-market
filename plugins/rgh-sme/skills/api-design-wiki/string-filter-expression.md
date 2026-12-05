---
type: concept
title: String Filter Expression
description: >
  Represent collection filters as parsed strings when server-side grammar
  evolution and readable compound conditions matter more than schema typing.
sources:
  - title: "API Design Patterns"
    resource: "Geewax, ch. 22"
---

A string filter and a structured query document can express equivalent logic,
but a text grammar lets the server add operators and functions without changing
generated client schemas. Familiar SQL-like syntax also remains readable as
`AND`, `OR`, membership, and nesting accumulate.

The flexibility transfers responsibility to the server: publish a grammar,
parse and validate expressions, bound evaluation cost, and provide precise
errors. Keep the core language narrow and extend it through
[named filter functions](filter-extension-functions.md).
