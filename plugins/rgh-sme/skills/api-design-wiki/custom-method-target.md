---
type: concept
title: Custom Method Target
description: >
  Attach a custom method to the resource or collection that is the operation's
  semantic focus.
sources:
  - title: "API Design Patterns"
    resource: "JJ Geewax, ch. 9"
---

Target a resource when the operation is primarily about that resource. Target
a collection when it acts on several members of the same collection, such as
`POST /users/1/emails:export`. An operation spanning the corresponding
collections beneath multiple parents can use a wildcard parent, such as
`POST /users/-/emails:archive`, with exact member identifiers in the request.

Choose the target by semantic focus, not merely by which data the operation
happens to touch.
