---
type: concept
title: Weighted Operation Quota
description: >
  Charge different quota units for operations whose provider-side costs differ
  materially.
sources:
  - title: "Patterns for API Design"
    resource: "Zimmermann et al., ch. 9"
---

A simple metadata read and a large upload should not necessarily consume the
same allowance. Assign documented weights by operation or operation group so a
quota reflects compute, storage, or bandwidth cost while remaining predictable
to clients.

Avoid opaque dynamic charges that clients cannot budget. Publish weights in the
[API description](minimum-api-description.md) and version changes that alter
reasonable usage expectations.
