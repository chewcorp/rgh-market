---
type: concept
title: "Backward-Compatibility Judgment Calls: What Actually Counts as Breaking"
description: >
  The naive breaking test — "does existing code still run?" — misses the
  real question, which is whether consumers could reasonably have depended
  on the old behavior; bug fixes, new fields, performance shifts, and
  semantic changes all need an explicit policy because each can break
  someone.
sources:
  - title: "API Design Patterns"
    resource: "API Design Patterns (Geewax), ch. 24"
---

Two server versions are compatible if swapping one for the other leaves
existing consumer code functioning — but "functioning" is a judgment call
shaped by consumer expectations, not a mechanical property. Categories that
deserve an explicit policy rather than case-by-case improvisation:

- **Adding functionality.** New fields on existing resources can break
  resource-constrained consumers (a memory-limited device overflowing on a
  response that grew one field, compounded across list responses). New
  resources rarely break callers directly, but consumers that enumerate
  resources (a backup tool) silently miss what they don't know about. New
  resources that *depend on* existing ones are trickiest: a sub-resource
  that must be deleted before its parent forces existing consumers to learn
  a concept they could previously ignore.
- **Fixing bugs.** Bugs that hard-fail are usually safe to fix — no
  consumer should depend on every request crashing. Subtler bugs are
  risky: if an invalid request silently "succeeded" with a nonsense
  result, someone likely depends on that behavior, and the fix converts
  their successes into errors. Whether a floating-point rounding fix is
  compatible depends entirely on consumer tolerance — irrelevant casually,
  critical for trajectory math.
- **Mandatory changes.** Legal or security mandates (data-regulation
  rework, cryptographic upgrades) remove the question of *whether* to
  change; the design question is how to minimize disruption — advance
  notice, a compliant version running alongside the old one until a
  deadline, then rejection of noncompliant traffic.
- **Under-the-hood changes.** Small performance shifts are compatible;
  large ones are effectively breaking (a 100× slowdown forces consumers
  onto async patterns — a de facto redesign imposed from below). Swapping
  an underlying model (classification, translation) improves output for
  some consumers and regresses others; consumers needing reproducible
  output must be able to opt out of the upgrade.
- **Semantic changes.** The broadest category: behavioral or meaning
  changes from permission models down to list ordering. Whether a new
  rate limit breaks anyone depends on defaults (existing resources
  grandfathered, or not?) and surfacing (an immediate error is obviously
  breaking, but even silent queue-and-delay breaks consumers asserting
  immediate consistency). No change can guarantee zero breakage; the
  standard is whether a consumer could *reasonably* expect the old
  behavior to hold for the version's lifetime.

This is the per-change discipline underneath [semantic
versioning](semantic-versioning-contract.md): the compatibility policy
decides which bucket a change falls into, SemVer merely labels it. And it
is [Hyrum's Law](hyrums-law.md) applied prospectively — at sufficient
scale, every observable behavior has a dependent, so "no reasonable
consumer depends on this" is a claim that needs evidence, not a default
assumption. See [backward vs. forward
compatibility](backward-and-forward-compatibility.md) for the two
directions such judgments must cover simultaneously.
