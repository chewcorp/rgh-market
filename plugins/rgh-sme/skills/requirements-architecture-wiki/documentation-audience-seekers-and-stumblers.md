---
type: concept
title: Documentation Audience Seekers and Stumblers
description: >
  Documentation readers arrive as seekers who know what they want or
  stumblers who need orientation — and each mode needs different
  structure, consistency, and upfront signaling.
sources:
  - title: Software Engineering at Google
    resource: "Software Engineering at Google (Winters, Manshreck, Wright, eds.), ch. 12"
---

Before writing, identify primary and secondary audiences by experience,
domain knowledge, and purpose — see [documentation type by
purpose](documentation-type-by-purpose.md) for reference versus design
versus tutorial splits. A further axis is **how** the reader arrives:

- **Seekers** know what they want and scan for a match. They need
  **consistency** — reference material (API comments, parameter lists)
  following a predictable format so scanning finds the answer quickly.
- **Stumblers** have only a vague goal. They need **clarity** — overviews
  at the top explaining purpose, explicit TL;DR statements flagging when
  a document is not for them, and progressive paths into detail.

Writing only for yourself wastes most readers' time as the organization
grows. Short documents often serve both modes better than long ones —
but brevity usually requires drafting fully first, then editing for
duplication (Pascal's shorter-letter problem).

Keep **customer** documentation (API users, integrators) separate from
**provider** documentation (maintainers, implementers): design-decision
rationale belongs in [design documents](design-document.md) and
[architectural decision capture](architectural-decision-capture.md), not
in reference material end users must wade through. Aligns with
[architecture documentation rules](architecture-documentation-rules.md)
write-for-the-reader principle.
