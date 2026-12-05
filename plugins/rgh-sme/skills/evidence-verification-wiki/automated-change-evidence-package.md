---
type: concept
title: Automated Change Evidence Package
description: >
  Assembling machine-readable deployment artifacts, test output, and ticket
  traceability into a change record so an external approver can verify a release
  without reconstructing evidence by hand.
sources:
  - title: "The DevOps Handbook: How to Create World-Class Agility, Reliability, and Security in Technology Organizations"
    resource: "The DevOps Handbook, 2nd Edition (Kim, Humble, Debois, Willis, Forsgren), ch. 23"
---

# Automated Change Evidence Package

Changes that still require human approval outside the deployment pipeline fail verification when the approver must hunt for context. An **automated change evidence package** is the practice of generating a complete, accurate change record from pipeline and planning-system data at release time — linked tickets, build manifests, automated test results, deployment scripts, dry-run output — rather than asking authors to retype narrative summaries.

Design goals:

- **Traceability without per-commit bureaucracy** — lightweight links (for example ticket numbers in version-control commit messages) connect a deployment back through commits to originating stories, defects, or incidents.
- **Machine-readable evidence over free text** — prefer structured links (JSON exports, queryable log references) that an approver or auditor can re-check independently over prose that cannot be validated automatically.
- **Release-level assembly** — tie a release identifier to every ticket resolved in that release and enumerate the commits and artifacts that implement it, so the package covers the full batch an approver is being asked to accept.

Mature pipelines can create the external change-system record (for example a ServiceNow request-for-change ticket linked to the planning ticket) automatically, populate it from CI output, and attach the same evidence an internal reviewer would need. Thorough, reproducible packages both shorten approval cycles for legitimately risky changes and build the track record that supports reclassifying low-risk pipeline changes as pre-approved standard changes elsewhere in the organization.

## Verification Action

When a change awaits external approval, inspect whether the package is **self-contained and checkable**: can an independent reviewer confirm what changed, why, who was affected, and what automated checks ran — without private conversations or manual log archaeology? Vague RFC text with no linked artifacts is weak evidence; compare [change description as verification record](change-description-as-verification-record.md) and [continuous audit evidence generation](continuous-audit-evidence-generation.md). If approval latency comes from approvers bouncing incomplete requests, fix the evidence assembly before debating the approval forum.
