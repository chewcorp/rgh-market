---
type: concept
title: Deduplication Window
description: >
  Bound request-response cache retention while covering realistic retry
  intervals.
sources:
  - title: "API Design Patterns"
    resource: "JJ Geewax, ch. 26"
---

Retaining request IDs forever is unnecessary and costly. Start with a short,
documented window appropriate to network retries and tune it from observed
traffic and cache capacity. Refresh expiry when a cached response is accessed
so an active retry sequence retains protection for a complete window.

After expiry, reuse may execute again. Clients therefore need the retention
window as part of the retry contract.
