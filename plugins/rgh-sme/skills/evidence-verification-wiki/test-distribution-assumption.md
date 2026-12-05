---
type: concept
title: Test Distribution Assumption
description: >
  A p-value is meaningful only when the assumed sampling distribution adequately describes the statistic under the null.
sources:
  - title: Data Science from Scratch, 2nd Edition
    resource: "Data Science from Scratch, 2nd Edition (Joel Grus), ch. 7"
---

Claims that an observation has a one-in-a-million chance “at random” silently
depend on a probability model. If the data are not approximately normal, or an
independence or large-sample approximation fails, a tail probability computed
from that model does not verify the claim.

Inspect the distribution, check model assumptions, and use simulation or an
appropriate alternative test where needed. This check precedes interpreting
the resulting [p-value](p-value-misinterpretation.md); correct arithmetic on an
invalid model remains invalid evidence.
