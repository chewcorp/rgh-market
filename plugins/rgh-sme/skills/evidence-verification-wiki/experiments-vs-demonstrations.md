---
type: concept
title: Experiments Versus Demonstrations
description: >
  A test is an experiment attempting to falsify a hypothesis, while a
  demonstration merely confirms the expected happy path and cannot surface
  new flaws.
sources:
  - title: "Taking Testing Seriously"
    resource: "Taking Testing Seriously (James Bach, Michael Bolton), ch. 2"
---

# Experiments Versus Demonstrations

A **demonstration** walks the expected path and confirms the product does what
was already believed — useful for showing, useless for finding. An
**experiment** attempts to falsify a hypothesis about the product: it predicts
an outcome, probes where the prediction could break, and treats surprise as
the payoff rather than the embarrassment.

Review evidence built from demonstrations inherits their blindness. A review
that re-ran the happy path "verified" only that the happy path still runs;
the flaws a reviewer was positioned to find — boundary conditions,
intermittent anomalies, failure modes — remain unexamined, and the resulting
confidence is confidence in the demonstration, not the product. Ask of any
cited test evidence: what hypothesis was at risk, and what result would have
counted as falsification? If nothing could have failed, nothing was tested —
see [precommitted evaluation criteria](precommitted-evaluation-criteria.md) for
locking in the falsification bar beforehand.

Experiments require the stance that seeks them — see
[reviewer stance and critical distance](reviewer-stance-and-critical-distance.md) —
and they are what [testing, not just checking](testing-vs-checking.md), consists of.
