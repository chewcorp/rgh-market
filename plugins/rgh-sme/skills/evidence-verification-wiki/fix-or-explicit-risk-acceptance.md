---
type: concept
title: Fix or Explicit Risk Acceptance
description: >
  Every problem an evaluation surfaces must end in either a fix or a recorded
  risk-acceptance decision, since identifying a risk and paying to remove it
  are separate cost-benefit calls.
sources:
  - title: "Software Architecture in Practice, 4th Edition"
    resource: "Software Architecture in Practice, 4th Edition (Bass, Clements, Kazman), ch. 21"
---

# Fix or Explicit Risk Acceptance

Evaluation *identifies* risky portions of a design; *fixing* them is a
separate cost-benefit decision, not an output of the evaluation. Conflating
the two produces both failure directions: risks silently kept because "the
review passed," and expensive fixes applied to risks cheaper to carry.

The discipline is binary closure: each surfaced problem becomes either a fix
with an owner, or an **explicit risk-acceptance decision** recorded with who
accepted it and why the exposure is tolerable (probability × impact against
the stakes — a safety-critical system and a console game price the same risk
very differently). Unaddressed and unaccepted findings are the defect, not
accepted risks.

How much evaluation a decision warrants scales with its importance, the number
of plausible alternatives, and whether "good enough" suffices — many option
pairs differ little in consequence, so picking one and moving on beats chasing
certainty of optimality. Report the remaining exposure honestly per
[verification accounting](verification-accounting.md), and structure the
findings themselves as [risks, non-risks, and risk themes](risks-nonrisks-and-risk-themes.md).
