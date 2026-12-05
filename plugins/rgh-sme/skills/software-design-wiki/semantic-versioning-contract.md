---
type: concept
title: "Semantic Versioning Contract: Major, Minor, Patch as Compatibility Signals"
description: >
  Semantic versioning encodes the compatibility impact of each change into
  the version number itself — breaking changes bump major, compatible
  additions bump minor, compatible fixes bump patch — so consumers can judge
  upgrade risk without auditing the full change history.
sources:
  - title: "Patterns for API Design"
    resource: "Patterns for API Design (Zimmermann et al.), ch. 8"
  - title: "API Design Patterns"
    resource: "API Design Patterns (Geewax), ch. 24"
---

A plain sequential version number says *that* something changed but not
*whether existing consumers survive the change*, forcing every consumer to
review documentation or run compatibility tests per release. The
three-number `major.minor.patch` scheme fixes the labeling: **major** for
incompatible, breaking changes (removing an operation, making an optional
field mandatory); **minor** for compatible new functionality (a new
operation, a new optional element) that code written against earlier minors
in the same major must still tolerate; **patch** for compatible bug fixes
that should carry zero compatibility risk. Code written for minor N is
guaranteed against later minors in the same major — but gains none of the
new functionality — while code for major N carries no guarantee against
major M.

The scheme only works if classification is honest, and classification is
genuinely hard: whether a change breaks anyone depends on consumer
expectations (see [backward-compatibility judgment
calls](backward-compatibility-judgment-calls.md)), so inconsistent
application lets breaking changes slip into minor releases. This needs
review-process vigilance, not just a naming convention. Two pragmatic
refinements: hide the patch number from consumers internally to avoid
accidental coupling to a number they were never meant to interpret, and
remember the scheme labels *identifiers*, not placement — the identifier
itself must still travel explicitly in the description and messages (a
[version identifier](interface-evolution-deprecation-versioning-extension.md)
prerequisite), or consumers cannot detect the incompatible version to
reject it.

Two structural facts bound the scheme's value. First, contract versioning
and implementation versioning usually diverge — a slow-moving contract can
be served by fast-moving releases — so version the public surface on its
own cadence rather than inheriting the build number. Second, consumers
pin to granular versions for as long as possible, which multiplies the
live versions a producer hosts; a deprecation policy ([aggressive
obsolescence](aggressive-obsolescence.md), [two versions in
production](two-versions-in-production.md)) is still needed to retire them.
And chronological numbering has an inherent limit: a consumer pinned to an
old major for stability cannot cherry-pick a feature added in a later major
without accepting everything in between.
