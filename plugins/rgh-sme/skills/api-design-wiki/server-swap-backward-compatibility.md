---
type: concept
title: Server-Swap Backward Compatibility
description: >
  A server change is backward compatible when existing clients continue to
  function after traffic moves from the old implementation to the new one.
sources:
  - title: "API Design Patterns"
    resource: "Geewax, ch. 24"
---

Evaluate compatibility from the independently deployed client's perspective,
not merely by schema diff. Substitute the new server behind the same version and
observe whether supported client behavior remains valid. Client and server
versions form a matrix, but API owners should state which existing client
combinations they promise to preserve.

Prefer injecting functionality compatibly into an existing version when the
policy allows it; introduce a new version when clients cannot remain unaware of
the change.
