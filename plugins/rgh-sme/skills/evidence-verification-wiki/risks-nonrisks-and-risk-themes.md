---
type: concept
title: Risks Non-Risks and Risk Themes
description: >
  Recording evaluation findings as risks, judged-safe non-risks, sensitivity
  and tradeoff points, then grouping scattered risks into themes mapped to
  threatened business goals.
sources:
  - title: "Software Architecture in Practice, 4th Edition"
    resource: "Software Architecture in Practice, 4th Edition (Bass, Clements, Kazman), ch. 21"
---

# Risks, Non-Risks, and Risk Themes

An evaluation whose only output is "problems found" leaves reviewers unable to
distinguish analyzed-and-safe from never-examined. A complete finding catalog
records four things per architectural approach examined:

- **Risks**: decisions that may cause undesirable consequences given stated
  requirements — the primary output.
- **Non-risks**: decisions walked through and judged safe. Explicit non-risks
  matter because silence is ambiguous: without them, no one can tell a checked
  decision from a skipped one.
- **Sensitivity points**: decisions with a marked effect on one response.
- **Tradeoff points**: decisions where two or more responses are both
  sensitive but move in opposite directions (faster fault detection costs
  bandwidth, for example).

Individual risks then get grouped into **risk themes** — cross-cutting
patterns pointing to systemic weakness in the architecture or even the
architecture *process and team* (scattered documentation gaps become "insufficient
attention to documentation"). Each theme is mapped back to the business goals
it threatens, which closes the loop: a technical-seeming finding becomes a
manager-legible threat to a goal management already committed to on record.

Even rudimentary back-of-the-envelope analysis suffices to establish the
decision-to-requirement link — the catalog's value is coverage and structure,
not analytic exhaustiveness. What happens to each risk next is a separate
decision — see [fix or explicit risk acceptance](fix-or-explicit-risk-acceptance.md).
