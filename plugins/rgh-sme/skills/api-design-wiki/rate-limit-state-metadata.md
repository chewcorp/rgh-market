---
type: concept
title: Rate-Limit State Metadata
description: >
  Return the applicable quota, remaining allowance, and reset time so responsible
  clients can pace requests before rejection.
sources:
  - title: "Patterns for API Design"
    resource: "Zimmermann et al., ch. 9"
---

Expose limit state in standardized or documented headers or metadata fields on
rate-limited responses. Values must identify the relevant scope and use an
unambiguous timestamp or duration unit.

Clients can use this information for queuing, caching, prioritization, and plan
selection. Treat it as [runtime metadata](runtime-metadata-element.md) with a
clear freshness policy.
