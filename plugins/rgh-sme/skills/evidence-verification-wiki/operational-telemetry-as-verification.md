---
type: concept
title: Operational Telemetry as Verification
description: >
  Production monitoring and operational review can detect fraud and failure modes
  that pre-release code review and change approval miss, and should be treated as
  an independent verification method rather than an ops-only concern.
sources:
  - title: "The DevOps Handbook: How to Create World-Class Agility, Reliability, and Security in Technology Organizations"
    resource: "The DevOps Handbook, 2nd Edition (Kim, Humble, Debois, Willis, Forsgren), ch. 23"
---

# Operational Telemetry as Verification

Pre-release controls — code review, separation of duty, change advisory approval — examine a change **before** it reaches production. They catch many defects but not all: a motivated insider with sufficient means, motive, and opportunity can plant malicious logic that looks legitimate on review.

A documented banking case: a developer embedded a backdoor in ATM software to trigger maintenance mode at chosen times and withdraw cash undetected by code review. The fraud occurred **despite** separation of duties and change approval. It was caught during a routine operations review when staff noticed ATMs in a city entering maintenance mode at unscheduled times — before the scheduled cash-reconciliation audit ran. Production telemetry and operational pattern review provided the independent signal; the pre-release control stack did not.

This does not make review useless; it means no single verification method covers every failure mode. Operational telemetry — logs, metrics, anomaly detection, routine operational meetings scanning for unexpected state transitions — is a **verification method** that fails differently from human review and should be triangulated with it. Security and audit functions that over-weight code review under-weight the ongoing evidence that production behavior matches intent.

## Verification Action

When substantiating a security or integrity claim, ask what **independent post-release checks** exist alongside pre-merge review. Claims resting only on "it was reviewed and approved" deserve lower confidence for insider-threat and subtle-logic scenarios. Prefer architectures that route deployment, access, and runtime behavior into queryable telemetry an auditor or reviewer can self-serve — see [continuous audit evidence generation](continuous-audit-evidence-generation.md) and [evidence triangulation](evidence-triangulation.md) for combining review, automation, and runtime observation.
