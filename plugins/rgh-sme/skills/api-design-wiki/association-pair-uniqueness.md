---
type: concept
title: Association Pair Uniqueness
description: >
  Enforce at most one active association resource for a given pair of participant
  identifiers.
sources:
  - title: "API Design Patterns"
    resource: "Geewax, ch. 14"
---

A generated association ID is not the only uniqueness key. Creating a second
resource for the same participant pair should return conflict even if its own ID
differs, otherwise membership metadata becomes ambiguous.

When history must retain repeated join/leave episodes, model active-state
uniqueness separately from immutable historical events rather than allowing
several simultaneous memberships.
