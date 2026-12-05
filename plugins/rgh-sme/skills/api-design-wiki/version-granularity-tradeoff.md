---
type: concept
title: Version Granularity Tradeoff
description: >
  More versions increase client choice and provider burden, while fewer versions
  simplify operation but force more change on every client.
sources:
  - title: "API Design Patterns"
    resource: "Geewax, ch. 24"
---

Treating every change as incompatible enables precise pinning but produces an
unmanageable chronological sequence. Treating every change as compatible leaves
clients no stability choice. A useful policy selects an intermediate granularity
and retires versions deliberately.

Version pinning is not arbitrary feature selection: choosing a point in time
accepts all changes accumulated before it. Design granularity around real client
profiles, not the illusion of unlimited choice.
