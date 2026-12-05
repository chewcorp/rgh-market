---
type: concept
title: Post-Deploy Mitigation Options
description: The three steady-state response patterns — feature toggle, fix forward, and roll back — that handover documentation should spell out so a maintainer can choose the least-risky recovery path when a deployment causes production impact.
sources:
  - title: "The DevOps Handbook"
    resource: "The DevOps Handbook (Kim et al.), ch. 16"
---

When a deployment causes unexpected production impact, an incoming operator needs more than a generic "call the developer" instruction. Handover and [release readiness](operational-release-readiness-plan.md) documentation should name three **post-deploy mitigation options**, when each is appropriate, and what preconditions make the riskier choices safe.

## Feature Toggle (Turn Off)

Disable the broken behavior via a feature flag or configuration switch **without redeploying**. This is usually the easiest and least risky first move when the system supports toggles: it stops customer impact quickly while leaving the rest of the release in place.

Document: which features have toggles, who can flip them, whether toggling requires approval, and how to verify the symptom cleared after the toggle.

## Fix Forward (Corrective Deploy)

Push a corrective change through the standard pipeline. This can be dangerous when done under pressure without guardrails, but is viable when automated testing, fast deploys, and sufficient telemetry exist to confirm the fix — the same prerequisites that make the [Emergency Fix Pipeline Rule](emergency-fix-pipeline-rule.md) workable rather than aspirational.

Document: minimum test evidence required before a fix-forward deploy, which metrics confirm success, and when fix-forward is **disallowed** (e.g., data migration already committed irreversibly).

## Roll Back (Revert Release)

Return the system to the previous known-good version — via feature toggle where the "off" state equals last-good behavior, or by pulling broken instances from rotation using blue-green or canary patterns. The [Operational Release Readiness Plan](operational-release-readiness-plan.md) rollback section should name explicit trigger criteria and the decision-maker authorized to invoke rollback.

## Choosing Among Options

Handover documentation should state a **default preference order** for this system (often: toggle if available, else roll back if automated, else fix forward only when pipeline speed and observability meet defined thresholds). Pair this with [Deployment Event Overlay on Metrics](deployment-event-overlay-on-metrics.md) so the operator can see impact begin and end on a shared timeline regardless of which option they choose.
