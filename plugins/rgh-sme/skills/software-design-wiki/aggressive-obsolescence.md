---
type: concept
title: "Aggressive Obsolescence: Release, Deprecate, Remove"
description: >
  Aggressive obsolescence announces a removal date for an interface or its
  parts and then deletes them on schedule, minimizing producer maintenance
  at the cost of forcing every dependent consumer onto the producer's
  migration timetable.
sources:
  - title: "Patterns for API Design"
    resource: "Patterns for API Design (Zimmermann et al.), ch. 8"
---

Three steps: **release** the interface into production use, **deprecate**
it (or parts of it) with an announced removal point, then **remove** it —
after which dependent calls fail or redirect. The deprecation clock is
*relative*: it starts when a part is flagged obsolete, not when the
interface was first published, which distinguishes this from a [limited
lifetime guarantee](limited-lifetime-guarantee.md) whose expiry is fixed up
front.

Two properties make this cheaper than whole-version retirement. First, it
is fine-grained: removing one obsolete operation or field only disturbs
consumers that actually depend on that part, so unaffected consumers need
not change at all and the codebase stays smaller. Second, deprecation and
removal timing can differ per part. The price is that the effort burden
lands entirely on consumers, who must do unplanned migration work on a
schedule fixed only at deprecation time — and notifying consumers is
genuinely hard for public interfaces with unknown client populations.
Keeping an accurate deprecated-parts list with removal timing, in the
interface description, is ongoing work the producer cannot skip.

This policy fits when producer needs outweigh consumer needs: a monopolist
can impose it with little friction, while a provider facing high-profile
consumers with easy alternatives cannot. Legal or economic forces sometimes
impose it outright (a currency union retiring national account-number
formats). Before removing anything, dependency-traceability tooling —
usage monitoring, log analysis — helps decide what is actually safe to
remove, which matters most where breaking a consumer is costliest. The same
mechanism can be used deliberately to force ecosystem-wide improvements,
such as retiring weak cryptography: obsolescence as a security instrument,
not just a maintenance one.
