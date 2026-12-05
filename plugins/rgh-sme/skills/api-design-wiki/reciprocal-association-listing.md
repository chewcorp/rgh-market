---
type: concept
title: Reciprocal Association Listing
description: >
  Expose paginated list operations from both sides of a many-to-many relationship
  even when only one side manages mutation.
sources:
  - title: "API Design Patterns"
    resource: "Geewax, chs. 14–15"
---

`ListGroupUsers` and `ListUserGroups` represent implicit subcollections for each
direction. Both support ordinary filtering and pagination, while
[association mutation](association-managing-side.md) remains nonreciprocal.

Do not inline an unbounded member collection on either resource; listing gives
the relationship a scalable read surface without making each association a
first-class resource.

For an [association resource](association-resource.md), these operations are
aliases for filtered association lists and can return the related resources
directly. Name the singular first component for the resource queried by and the
plural second component for what is returned.
