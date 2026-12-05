---
type: concept
title: Explicit API Compatibility Policy
description: >
  Publish which additive, corrective, semantic, and nonfunctional changes may
  occur within one API version.
sources:
  - title: "API Design Patterns"
    resource: "Geewax, ch. 24"
---

There is no universal definition of backward compatibility. A constrained IoT
client, reproducible data pipeline, and rapidly evolving application tolerate
different changes. State whether a version may gain fields, resources, methods,
bug fixes, performance shifts, model changes, ordering changes, or new defaults.

Use [server-swap compatibility](server-swap-backward-compatibility.md) as the
operational test and document exceptions for mandatory legal or security
changes, including notice and migration expectations.
