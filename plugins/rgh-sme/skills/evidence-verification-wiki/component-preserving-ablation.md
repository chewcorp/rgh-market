---
type: concept
title: Component-Preserving Ablation
description: >
  A mechanism ablation should disrupt the target component while preserving other information and structural cues that could independently affect the outcome.
sources:
  - title: "Rethinking the Role of Demonstrations: What Makes In-Context Learning Work?"
    resource: "Rethinking the Role of Demonstrations: What Makes In-Context Learning Work? (Min et al.), full paper, pp. 1–19"
---

Demonstrations combine input distribution, output space, pair format, and
input-output correspondence. Removing labels entirely changes both the mapping
and the sequence format, so it cannot isolate mapping. Likewise, replacing
varied content with a constant can introduce a separator-like pattern and
change the structure being tested.

Design variants that preserve nuisance components while altering one target:
shuffle pairings to disrupt correspondence, use matched out-of-distribution
inputs to test input distribution, or substitute an equal-size label set to
test output-space effects. Interpret residual differences cautiously when the
control also changes repetition, diversity, or generation demands.

Varying the degree of disruption, demonstration count, prompt template, and
sampling distribution provides converging checks on whether the result is an
artefact of one ablation construction. These are robustness checks on the same
mechanism claim, not independent replications of its generality.
