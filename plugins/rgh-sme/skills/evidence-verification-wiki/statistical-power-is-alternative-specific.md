---
type: concept
title: Statistical Power Is Alternative-Specific
description: >
  The probability that a test detects a false null can be evaluated only against a concrete alternative effect, not against the vague condition that the null is untrue.
sources:
  - title: Data Science from Scratch, 2nd Edition
    resource: "Data Science from Scratch, 2nd Edition (Joel Grus), ch. 7"
---

Significance controls the probability of rejecting a true null under the test's
assumptions. Power controls the probability of rejecting the null when a
specified alternative is true. Different effect sizes and one- versus two-sided
alternatives produce different power, so “the study was powered” is incomplete
without the target effect and test direction.

When reviewing a negative result, check whether the design had enough power to
detect the effect the claim cares about. Failure to reject a null is weak
evidence of no meaningful effect when the test would usually miss that effect.
