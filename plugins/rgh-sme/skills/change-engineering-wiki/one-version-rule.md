---
type: concept
title: One Version Rule
description: >
  For every dependency, the organization maintains exactly one canonical
  version so developers never choose "which version should I depend on?" —
  the discipline that makes trunk-based delivery scalable.
sources:
  - title: "Software Engineering at Google"
    resource: "Software Engineering at Google (Winters, Manshreck, Wright), ch. 16"
---

# One Version Rule

The **One-Version Rule** extends "single source of truth" to dependencies:
for every library or component in the repository, there must be only one
version to choose. Developers must never face "what version of this
component should I depend upon?"

For third-party packages, steady state means one checked-in version (pinned
copies bundled inside other releases sometimes violate this in practice).
For internal packages, forking without repackaging/renaming is forbidden — it
must always be technically safe to mix the original and any fork in the same
project without special effort.

**Why choice is expensive:** when teams fork shared infrastructure in place
(same library name, different code), any project depending on both original
and fork either fails to build or hits hard-to-diagnose runtime bugs from
linking mismatched versions. The fork **partitions the codebase** — adding
a "simple" new dependency can require running the entire codebase's tests
to detect partition violations. Java **shading** (renaming a library's
internal symbols) can hide function-level conflicts but cannot isolate
**vocabulary types** passed between packages — shading and similar tricks
patch around, rather than solve, multiple-versions-in-one-binary.

The rule isn't absolutely rigid: during a library upgrade, two versions may
briefly coexist while usage migrates incrementally, with new dependencies on
the old version blocked. The core discipline is eliminating choice at the
point of adding a dependency.

Lack of choice can feel arbitrary to an individual developer but is a
critical scaling component — it removes merge-strategy debates, diamond
dependencies, lost work, and wasted effort across thousands of teams.

This principle matters more than physical repo layout: [virtual
monorepo](virtual-monorepo.md) approaches can honor One-Version without a
single giant repository. It underpins [trunk-based
development](trunk-based-development.md) — long-lived dev branches re-
introduce version choice (depending on a branch-only "Widget" is depending
on a branch, not trunk).
