---
type: concept
title: Correlation Claim Scope
description: >
  A correlation coefficient describes linear co-variation, not the existence of every relationship or the practical magnitude of an effect.
sources:
  - title: Data Science from Scratch, 2nd Edition
    resource: "Data Science from Scratch, 2nd Edition (Joel Grus), ch. 5"
---

Zero correlation can coexist with an exact nonlinear relationship, while
perfect correlation can accompany changes too small to matter operationally.
Correlation is unitless and normalised, so it does not report outcome magnitude
or decision relevance.

Verify claims separately: inspect the relationship's shape, estimate its scale
in original units, and assess practical importance. Do not upgrade “low linear
association” to “no relationship,” or “high correlation” to “large effect” or
[causation](correlation-vs-causation.md).
