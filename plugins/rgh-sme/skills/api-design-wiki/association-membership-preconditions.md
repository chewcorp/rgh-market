---
type: concept
title: Association Membership Preconditions
description: >
  Adding an existing membership and removing an absent membership should return
  distinct precondition errors.
sources:
  - title: "API Design Patterns"
    resource: "Geewax, ch. 15"
---

An add operation against an existing association returns conflict; removal of a
nonexistent association returns failed precondition. These outcomes distinguish
whether the request changed state while still letting a client seeking an end
state treat conflict-after-add as already satisfied.

Document retry and idempotency expectations explicitly rather than silently
turning both operations into no-ops.
