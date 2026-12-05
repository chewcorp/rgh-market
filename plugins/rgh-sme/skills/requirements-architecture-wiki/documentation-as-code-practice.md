---
type: concept
title: Documentation as Code Practice
description: >
  Treat documentation like code — source-controlled, owned, reviewed,
  bug-tracked, and updated in the same change as the system it describes —
  so it stays current rather than rotting in ownerless wikis.
sources:
  - title: Software Engineering at Google
    resource: "Software Engineering at Google (Winters, Manshreck, Wright, eds.), ch. 12"
---

Documentation includes every supplemental text engineers need — not only
standalone docs but **code comments**, which often constitute most of
what an engineer writes. Unlike tests, documentation's benefits accrue
downstream to readers hundreds or thousands of times, amortizing author
cost — but that delayed payoff is why writers underinvest unless process
forces maintenance.

**Documentation as code** means:

- Internal policies and style rules, like code standards
- Storage under version control beside what it describes
- **Clear ownership** — ownerless docs go stale; designate **canonical
  documentation** when duplicates exist and consolidate or deprecate the rest
- Review on change, ideally in the same changelist as code updates
- Issues tracked like code defects
- Periodic evaluation for accuracy and freshness

The anti-pattern is a shared wiki without owners: duplicates proliferate,
nobody who uses bad docs can fix them, and maintainers rarely revisit
what they wrote. Moving critical docs into source control with named
owners and review leverage existing developer workflows — the same shift
[code as architecture documentation](code-as-architecture-documentation.md)
 argues for ADRs alongside implementations.

Writing documentation also **tests design clarity**: if an API or
requirement cannot be explained, it may not be designed well enough yet —
a reason to document during design, not after release.
