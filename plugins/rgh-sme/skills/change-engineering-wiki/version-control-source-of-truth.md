---
type: concept
title: Version Control Source of Truth
description: >
  Scaling delivery requires one repository and one branch whose head is
  canonical — without that, release coordination and onboarding devolve
  into manual lists that reinvent centralized truth.
sources:
  - title: "Software Engineering at Google"
    resource: "Software Engineering at Google (Winters, Manshreck, Wright), ch. 16"
---

# Version Control Source of Truth

Software engineering is programming integrated over time. A VCS maps
(filename, time, branch) → contents; the default branch — head, trunk, or
main — is where the organization agrees "done" lives.

**Centralized VCS** bakes source-of-truth into the design: trunk-at-head
is canonical and checkouts default to it. **Distributed VCS** has no
inherent single copy — well-managed projects still declare one branch in
one repository as truth (merge to trunk on the primary repo means done).

Without a clear source of truth, ensuring a release includes all ready
features requires everyone to sign off (doesn't scale) or someone to
maintain a feature list — which reinvents a centralized truth. Onboarding
needs a known-good copy answer. Sublinear human effort as teams grow
requires one repository and one branch to be the actual source of truth.

Truth can be hierarchical: an org, a vendor, and an upstream maintainer
may each have their own canonical repo for the same project, with periodic
upstream pushes. What matters is **no uncertainty about where a given
change should land** — trunk is the technology default, but policy can
designate another branch.

Most VCS policy lives in branch management on top of the technology. The
[one version rule](one-version-rule.md) and [trunk-based
development](trunk-based-development.md) are the delivery-safety
expressions of source-of-truth discipline: one place to commit, one
canonical dependency graph, one buildable head for [CI as
alerting](ci-as-alerting.md) and [presubmit vs postsubmit test
gating](presubmit-vs-postsubmit-test-gating.md).

Pair with [deployment pipeline traceability](deployment-pipeline-traceability.md)
so production can be traced back to the exact commit that was canonical at
build time.
