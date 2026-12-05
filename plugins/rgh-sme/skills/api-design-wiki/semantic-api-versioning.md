---
type: concept
title: Semantic API Versioning
description: >
  Label incompatible changes as major, compatible features as minor, and
  compatible fixes as patch releases under a published compatibility policy.
sources:
  - title: "API Design Patterns"
    resource: "Geewax, ch. 24"
---

`MAJOR.MINOR.PATCH` communicates expected migration impact only after the API
defines what counts as compatible. Clients for one major should continue to
work across later minor and patch releases, while a major increment makes no
such promise.

Fine-grained pinning improves traceability but can create many hosted versions
and cannot let a client cherry-pick one later feature without intervening
changes. Pair semantic labels with a deprecation policy that bounds support.
