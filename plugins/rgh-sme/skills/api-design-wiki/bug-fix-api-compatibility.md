---
type: concept
title: Bug-Fix API Compatibility
description: >
  A bug fix is compatible only when clients could not reasonably depend on the
  old observable behavior.
sources:
  - title: "API Design Patterns"
    resource: "Geewax, ch. 24"
---

Repairing an unconditional server crash is usually safe because failure carries
no useful contract. Correcting a request that previously returned a strange but
successful result can break code that normalized, stored, or asserted that
result. Numerical precision and validation fixes are common examples.

Classify the observed behavior against the
[explicit compatibility policy](explicit-api-compatibility-policy.md), measure
client use where possible, and version or stage the correction when dependence
is plausible.
