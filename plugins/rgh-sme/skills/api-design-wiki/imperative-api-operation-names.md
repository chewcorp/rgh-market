---
type: concept
title: Imperative API Operation Names
description: >
  Name network operations as imperative verb-noun commands whose result shape
  and remote effect are clear.
sources:
  - title: "API Design Patterns"
    resource: "Geewax, ch. 3"
---

Standard operations such as `CreateBook`, `GetBook`, and `DeleteBook` state what
the caller asks the server to do. Indicative names such as `isValid` obscure
whether a remote call occurs and whether the response is Boolean or diagnostic.
Prefer an operation such as `GetValidationErrors` when it communicates a richer
result contract.

Follow the API's established standard-method grammar before inventing synonyms.
