---
type: concept
title: ADR Why-Statement Record
description: >
  Record each consequential choice as a why-statement naming context, need,
  chosen option, neglected alternatives, benefit, and accepted cost, so the
  decision stays defensible without re-litigation.
sources:
  - title: "Patterns for API Design"
    resource: "Patterns for API Design (Zimmermann, Stocker, Lübke, Zdun, Pautasso), ch. 3"
  - title: "Software Architecture in Practice, 4th Edition"
    resource: "Software Architecture in Practice, 4th Edition (Len Bass, Paul Clements, Rick Kazman), ch. 22"
---

Selecting an option — a pattern, a vendor, a scope — is an architectural
decision to be made and justified, not a preference to be asserted. Each
candidate option's forces (its pros, cons, and consequences) are the decision
criteria: frame the choice as a comparison among named alternatives
([compare-and-contrast-framing](compare-and-contrast-framing.md)) evaluated
against those forces, rather than a yes/no on the favorite.

Write the outcome as a why-statement: "In the context of
[feature/component], facing [requirement/quality goal], we decided for
[option chosen] and neglected [alternatives], to achieve [benefit],
accepting that [negative consequences]." Every slot in that sentence does
work: context and need pin which decision this actually was
([requirements-for-a-real-decision](requirements-for-a-real-decision.md));
naming the neglected alternatives shows each received
[fair-treatment-of-objections](fair-treatment-of-objections.md) instead of
silent dismissal; the accepted cost records the trade-off the group signed up
for, which is what makes the decision revisitable later on evidence rather
than on memory of the argument.

Capture the reasoning as the decision is made, not afterward — a finished
diagram shows the result of a thought process, not the reasoning that
produced it, and the reasoning will not be reconstructable from memory later
([judgment-pre-commitment](judgment-pre-commitment.md)). Minimum viable form
is a table pairing each design decision and its location with its rationale
and assumptions, including the alternatives discarded; richer records add
what evidence justified it, who did what, why shortcuts were taken, and what
trade-offs were accepted. Scale the effort with criticality: decisions tied
to the most important quality-attribute satisfactions deserve the most
careful recording, since most design decisions are "good enough" rather than
provably optimal and need their associated risks logged for later review.
The most avid reader of all this is the future architect — possibly yourself
— who cannot be expected to recall today's intertwined minute decisions any
other way. Link each record to the specific goal or requirement that
motivated it, so coverage can be checked instead of assumed.

Treat scope expansion as a new decision, not drift: when an internal-only
solution graduates to a wider audience, that graduation is itself a choice
that reopens dependent decisions (security, funding, life-cycle commitments)
made under the old scope — record it explicitly rather than letting usage
creep decide by default
([reversibility-as-decision-criterion](reversibility-as-decision-criterion.md)).
Keep the records where the next similar decision can find them instead of
scattered across threads and drives
([searchable-decision-archive](searchable-decision-archive.md)).
