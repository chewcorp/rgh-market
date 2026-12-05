---
type: concept
title: Public API Test Front Door
description: >
  Exercise a unit through the same supported entry points its real clients use
  so tests encode genuine contracts.
sources:
  - title: "Software Engineering at Google"
    resource: "Winters, Manshreck, and Wright, ch. 14"
---

Testing through a public API makes a failure correspond to something a real
client could observe. Reaching into helpers, private methods, or serialized
internal forms makes harmless restructuring appear as breakage and prevents
tests from serving as usage examples.

Public means supported outside the owning implementation boundary, not merely a
language access modifier. A helper used only behind one owner should be tested
through that owner; a general support library exposed to clients merits direct
tests of its own contract.
