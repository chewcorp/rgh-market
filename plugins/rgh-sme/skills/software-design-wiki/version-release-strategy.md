---
type: concept
title: "Version Release Strategy: Perpetual Stability vs. Sliding-Window Instability"
description: >
  A release strategy decides where incompatible changes accumulate and how
  many versions stay live — either folding compatible change into one
  long-lived version and batching breakage into rare majors, or cycling
  versions through a preview-current-deprecated-deleted sliding window.
sources:
  - title: "API Design Patterns"
    resource: "API Design Patterns (Geewax), ch. 24"
---

**Perpetual stability** labels everything existing as "version N," folds
every backward-compatible change directly into N, and accumulates
incompatible changes in an unreleased N+1 until there is enough to merit
shipping it. This suits interfaces where compatible change is the norm and
the incompatibility bar is high: most consumers land in the "okay"
satisfaction bucket on a stable contract. It fails at both extremes: if
consumers need exact-version pinning (constrained devices that cannot
absorb rolled-in changes), folding breaks them; if nearly everything
counts as incompatible, versions explode into the hundreds.

**Sliding-window instability** (called "agile instability" in the source)
instead runs versions through a fixed lifecycle — Preview (anything goes)
→ Current (frozen except mandatory fixes) → Deprecated (removal clock
running) → Deleted — with exactly one Current and one Preview live at a
time. This caps the concurrently supported versions by construction and
forces continual improvement, at the price that code against a Current
version is virtually guaranteed to stop working eventually: there is no
long-term stability promise. It suits engaged consumers who value new
functionality over write-once stability, and punishes consumers who want to
forget the integration for years.

The lifecycle states map directly onto the retirement policies: the
Preview state is an [experimental preview](experimental-preview.md), the
Current-plus-one window is [two versions in
production](two-versions-in-production.md), and the Deprecated→Deleted
transition is [aggressive obsolescence](aggressive-obsolescence.md) with a
[limited lifetime guarantee](limited-lifetime-guarantee.md) supplying the
removal clock. Choosing a strategy therefore means choosing *which*
guarantee the interface's consumers get — stability with pinning pain, or
freshness with forced migration — a choice that belongs in the [versioning
policy trade-offs](versioning-policy-trade-offs.md), not left to improvise
per release.
