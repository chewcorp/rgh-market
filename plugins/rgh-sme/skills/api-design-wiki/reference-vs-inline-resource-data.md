---
type: concept
title: Reference vs. Inline Resource Data
description: >
  Inline related data for a frequent bounded read, but reference it when the
  data is shared, large, independently mutable, or rarely needed.
sources:
  - title: "API Design Patterns"
    resource: "Geewax, chs. 4 and 13"
  - title: "Patterns for API Design"
    resource: "Zimmermann et al., ch. 7"
---

Inlining saves a follow-up request and can optimize the common read path, but it
adds bytes to every response and duplicates data whose updates may need
propagation. A reference preserves one source of truth and independent lifecycle
at the cost of another lookup.

Embedding also creates write ambiguity: clients may not know whether a nested
copy is mutable through the owner or only through the referenced resource's own
endpoint. Prefer references by default and introduce explicit response expansion
or query composition when call count becomes a demonstrated problem.

Optimize the common case without making advanced cases impossible. Shared data
whose identity or content changes independently should normally be a referenced
resource; small owner-specific data can remain embedded.

Different change velocities favor links because clients can cache slow-changing
master data separately from fast-changing operational data. A
[mixed representation](mixed-embedded-and-linked-representation.md) can embed
the common bounded subset and link the full authoritative resource.
