---
type: concept
title: Immutable Association Participants
description: >
  The two participant references of an association resource should not change
  after creation.
sources:
  - title: "API Design Patterns"
    resource: "Geewax, ch. 14"
---

Changing one participant transforms the association into a different
relationship and undermines [pair uniqueness](association-pair-uniqueness.md).
To move membership, delete the old association and create a new one; updates may
change only relationship metadata such as role or expiry.

Mark participant fields immutable in the contract and define whether attempted
updates are ignored or rejected consistently with the API's field policy.
