---
type: concept
title: Deduplication Response Fidelity
description: >
  Replay the original response for a duplicate request even when underlying
  resource state has since changed.
sources:
  - title: "API Design Patterns"
    resource: "JJ Geewax, ch. 26"
---

Deduplication answers what the lost original response contained, not what the
resource looks like now. Cache the full response rather than a success marker
or a reconstruction, and do not update it as live state changes.

The replay can therefore be stale by design. Clients that need current state
should perform a subsequent read; changing the cached response would destroy
the retry's stable outcome.
