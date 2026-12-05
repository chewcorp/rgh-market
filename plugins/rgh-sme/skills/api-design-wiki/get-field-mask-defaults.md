---
type: concept
title: Get Field-Mask Defaults
description: >
  An omitted retrieval mask should return the normal complete representation,
  with documented opt-in exceptions for exceptionally costly fields.
sources:
  - title: "API Design Patterns"
    resource: "Geewax, ch. 8"
---

Adding partial retrieval must not silently make ordinary get incomplete. Return
all standard fields when the mask is absent; exclude only fields whose size or
computation cost justifies explicit opt-in, and mark those fields in the API
description.

Support `*` as the request for every field, including costly fields and fields
added after the client was built. Apply retrieval-mask support consistently
across resources if the API adopts it.
