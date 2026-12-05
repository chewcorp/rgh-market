---
type: concept
title: Information-Holder Lifecycle Role
description: >
  Refine a data endpoint according to the longevity, mutability, and reference
  patterns of the information it governs.
sources:
  - title: "Patterns for API Design"
    resource: "Zimmermann et al., ch. 3"
---

Operational data is short-lived and frequently changed; master data is
long-lived, widely referenced, and quality-sensitive; reference data is
long-lived and client-immutable. These roles imply different mutation,
deletion, consistency, security, and caching policies.

Expose reference data as a read-only source of truth rather than hardcoding
copies into clients. Treat deletion of widely referenced master data as a
controlled lifecycle transition rather than ordinary physical removal.
