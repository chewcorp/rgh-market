---
type: concept
title: Purposeful Resource Relationships
description: >
  Model a resource relationship only when it enables behavior fundamental to
  the API rather than merely mirroring a rich internal data model.
sources:
  - title: "API Design Patterns"
    resource: "Geewax, ch. 4"
---

Every reference creates integrity, deletion, authorization, and scale questions
in both directions, even when only one pointer appears on the wire. A popular
resource can acquire millions of reverse dependents, turning removal or change
into a large fan-out operation.

Keep relationships that define the product's essential behavior and omit
nice-to-have graph edges. Clients can often use filtering or explicit queries
without making every conceptual association part of the stored contract.
