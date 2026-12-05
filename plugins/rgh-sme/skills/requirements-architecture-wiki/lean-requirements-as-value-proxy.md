---
type: concept
title: Lean Requirements as Value Proxy
description: >
  In lean thinking, requirements are not ends in themselves but carriers
  of value through the enterprise from concept to cash — and reducing
  batch sizes between stages shortens feedback and waste.
sources:
  - title: "Agile Software Requirements: Lean Requirements Practices for Teams, Programs, and the Enterprise"
    resource: "Agile Software Requirements: Lean Requirements Practices for Teams, Programs, and the Enterprise (Dean Leffingwell), ch. 1"
---

Lean software treats requirements as a **proxy for value delivery** —
what the customer needs — flowing through a chain from concept to cash:
requirements → code → test → delivery. The job is to optimize each stage
and minimize delay ("whitespace") between them, not to maximize requirements
artifact completeness for its own sake.

Key documentation implications from product-development flow principles:

- **Reduce batch sizes** — especially the transport batch between teams
  and roles; large batches create variability and delay quality feedback.
  Small increments require investment in test automation, continuous
  integration, and loosely coupled architecture but truncate unsuccessful
  paths faster.
- **Manage queues and utilization** — operate below peak utilization to
  preserve responsiveness; queue length affects predictable wait times.
- **Exploit variability** — unlike manufacturing, software variability
  is inherent; systems should expect and design for it rather than
  pretending it away in fixed plans.
- **Decentralize control** — fast pace makes routing every decision up
  the chain impractical; teams need authority to act with fast feedback
  for correction.

Requirements documentation at enterprise scale should trace how value
flows through the [Agile Enterprise Big Picture](agile-enterprise-big-picture.md)
without encumbering the teams that actually build and test code.
