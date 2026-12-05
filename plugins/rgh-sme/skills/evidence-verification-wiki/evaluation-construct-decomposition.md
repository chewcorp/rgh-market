---
type: concept
title: Evaluation Construct Decomposition
description: >
  A system-quality claim should be decomposed into distinct measurable constructs because aggregate or proxy scores can improve while a critical property does not.
sources:
  - title: Assisting in Writing Wikipedia-like Articles From Scratch with Large Language Models
    resource: "Assisting in Writing Wikipedia-like Articles From Scratch with Large Language Models (Shao et al.), full paper, pp. 1–27"
---

Organisation, coverage, relevance, interest, citation recall, citation
precision, and human verifiability are related but not interchangeable. A
system can improve breadth and structure while leaving factual checkability
unchanged. Reporting a single grounding or quality score would hide that
trade-off.

Define the target constructs before evaluation, use a metric appropriate to
each, and inspect disagreement among them as evidence rather than noise. This
is an application of [evidence quality dimensions](evidence-quality-dimensions.md)
to evaluation design and protects against letting an easy proxy stand in for
the property the claim actually names.
