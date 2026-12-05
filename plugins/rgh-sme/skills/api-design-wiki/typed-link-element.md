---
type: concept
title: Typed Link Element
description: >
  A link should pair a network-addressable target with a documented relation
  that explains why and how a client may follow it.
sources:
  - title: "Patterns for API Design"
    resource: "Zimmermann et al., ch. 6"
---

An address alone does not tell a program whether the link means self, next page,
details, undo, or a state transition. Use standardized relation names where
available and document method, parameters, media type, and response contract for
the target operation.

Links inherit identifier stability and security concerns plus network failure
and redirection. Validate supplied URIs and make clients tolerate unavailable or
moved targets according to the cross-reference policy.
