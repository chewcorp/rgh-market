---
type: concept
title: Virtual Monorepo
description: >
  Stitch fine-grained physical repos into one agreed commit ordering and
  dependency graph so teams get monorepo-style One-Version discipline
  without a single giant repository.
sources:
  - title: "Software Engineering at Google"
    resource: "Software Engineering at Google (Winters, Manshreck, Wright), ch. 16"
---

# Virtual Monorepo

A physical **monorepo** puts almost all source in one repository so the
[one version rule](one-version-rule.md) becomes nearly automatic — no process
to decide canonical versions, no hunt for which repos matter, and tooling
sees what everyone else is doing. That is not the only structure that works;
manyrepo can be fine when One-Version discipline is enforced another way.

A **virtual monorepo (VMR)** synthesizes monorepo *functionality* from
separate repos: an agreed-upon commit ordering and dependency graph via Git
submodules, Bazel external dependencies, CMake subprojects, or similar
linkage. Inter-repo dependencies stay unpinned — "at head" / trunk-based —
so developers still don't choose among library versions.

**When to prefer which:**

- **True monorepo** — strong fit when every project shares identical
  secrecy, legal, privacy, and security requirements; common utilities
  and visibility are high value.
- **Fine-grained repos + VMR** — better when projects differ in compliance
  or isolation needs, when Git scale limits (millions of commits, large
  binaries) bite, or when storage/clone cost dominates.

Repo structure is analogous to filesystem layout — trade-offs in outage
resilience, size, performance, and cross-boundary referencing. The industry
trend is lightweight inter-repo linkage in VCS or build systems to stitch
VMRs across org boundaries as cross-package CI and version-bumping tooling
matures — treating version numbers increasingly as timestamps and avoiding
[version skew during rollout](version-skew-during-rollout.md) as a costly
time dimension.

Pair VMR discipline with [trunk-based development](trunk-based-development.md)
and [independent deployability](independent-deployability.md) where services
must ship on their own cadence without forcing synchronized fleet releases.
