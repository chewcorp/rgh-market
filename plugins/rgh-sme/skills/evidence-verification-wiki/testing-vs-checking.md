---
type: concept
title: Testing Versus Checking
description: >
  Testing is human evaluation of quality through experiencing and exploring a
  product, while checking is mechanistic verification of explicit propositions
  — tools check, people test.
sources:
  - title: "Taking Testing Seriously"
    resource: "Taking Testing Seriously (James Bach, Michael Bolton), ch. 2"
---

# Testing Versus Checking

**Checking** verifies factual status: the mechanistic, algorithmic confirmation
of explicit binary propositions about a product. **Testing** evaluates the
product by learning about it through experiencing, exploring, and
experimenting — a human, cognitive, social, and technical process. Checking
cannot evaluate quality because quality is value to some person, an opinion no
proposition-verifier can settle. Checking is embedded *within* testing, the
way compiling is embedded within programming: necessary machinery, not the
activity itself.

The confusion matters because a passing check suite is routinely presented as
tested quality. A check confirms the proposition it encodes and nothing else;
only a tester deciding what is worth probing, noticing what the check did not
cover, and judging whether the result serves anyone's purpose turns checks
into evidence about quality. Evaluating quality therefore requires human
qualitative **assessment** — quantitative metrics without that context
misrepresent reality, however precise the numbers look.

Verification strategy follows the split: automate checks for the propositions
worth re-verifying mechanically (see
[automated checks before human review](automated-checks-before-human-review.md)),
but staff the evaluation itself with testers empowered to explore past the
suite — running [experiments, not demonstrations](experiments-vs-demonstrations.md),
from a [suspicious stance](reviewer-stance-and-critical-distance.md).
