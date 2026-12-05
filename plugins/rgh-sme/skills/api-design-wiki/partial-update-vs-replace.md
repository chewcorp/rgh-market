---
type: concept
title: Partial Update vs Replace
description: >
  Distinguish changing named fields from making a resource exactly match a
  complete representation.
sources:
  - title: "API Design Patterns"
    resource: "JJ Geewax, ch. 7"
---

Update with PATCH changes only fields selected by the caller. Replace with PUT
sets the resource to exactly the supplied representation and removes omitted
fields, including fields unknown to an older client.

Replacement should not silently collapse create-only and update-only intent.
Although PUT can sometimes create a missing resource, callers often need an
explicit guarantee that a resource was absent or present before the operation.
