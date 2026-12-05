---
type: concept
title: Test Accuracy as Signal and Noise
description: >
  A useful test detects real regressions while remaining quiet across
  behavior-preserving changes.
sources:
  - title: "Unit Testing Principles, Practices, and Patterns"
    resource: "Khorikov, ch. 4"
---

Regression protection reduces false negatives: broken behavior that the suite
misses. Resistance to refactoring reduces false positives: correct behavior
that triggers a failure because internal structure changed. Together they
determine whether a red test is trusted as meaningful signal.

False positives become increasingly damaging as a codebase ages and
refactoring becomes essential. A noisy suite teaches developers to ignore or
disable failures, undermining the same safety net that should support change.
