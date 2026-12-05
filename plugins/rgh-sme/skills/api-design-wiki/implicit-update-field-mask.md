---
type: concept
title: Implicit Update Field Mask
description: >
  When a PATCH omits its mask, infer updated dotted paths recursively from fields
  present in the request body.
sources:
  - title: "API Design Patterns"
    resource: "Geewax, ch. 8"
---

Defaulting update to every resource field would turn PATCH into replace. Instead,
walk the body and add every explicitly present leaf to the inferred mask. A
present `null` is an update; an absent field is unchanged.

Inference keeps simple partial updates concise while an explicit mask remains
available for operations that presence alone cannot express.
