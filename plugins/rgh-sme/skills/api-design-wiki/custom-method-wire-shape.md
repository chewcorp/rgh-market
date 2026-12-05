---
type: concept
title: Custom Method Wire Shape
description: >
  Expose nonstandard resource actions with an explicit verb and an unambiguous
  action separator.
sources:
  - title: "API Design Patterns"
    resource: "JJ Geewax, ch. 9"
---

Represent a custom action as `POST /resource/path:verb` and name its RPC
`VerbNoun`, such as `POST /rockets/123:launch` and `LaunchRocket`. The colon
separates the action from the resource path, while POST makes potentially
side-effecting semantics explicit.

Use GET only when the operation is both safe and idempotent; a readable
singleton sub-resource is often clearer. Do not use custom verbs merely to
parameterize a standard method.
