---
type: concept
title: Performance Gain Does Not Identify Learning Mechanism
description: >
  Improved task accuracy after adding demonstrations does not by itself show that the model learned the demonstrated input-output mapping.
sources:
  - title: "Rethinking the Role of Demonstrations: What Makes In-Context Learning Work?"
    resource: "Rethinking the Role of Demonstrations: What Makes In-Context Learning Work? (Min et al.), full paper, pp. 1–19"
---

Examples simultaneously expose several properties: input distribution, output
label set, formatting, ordering, and the pairing between each input and output.
A score increase is compatible with adaptation to any of these cues or with
activation of a capability learned during pretraining. It therefore cannot
verify the stronger mechanism claim that a new task mapping was acquired at
inference time.

The cues can affect inference methods differently. A model that generates
labels can benefit from seeing the output vocabulary, while a model that scores
candidate labels may benefit more from the input distribution. Review mechanism
claims against the exact inference procedure rather than treating “the model”
as one invariant experimental subject.

Use component-preserving ablations and strong baselines to isolate the claimed
cause. Retain inputs, labels, and format while disrupting only pairings, and
state precisely what that intervention can establish. Apply
[claim scope calibration](claim-scope-calibration.md) to avoid generalising the
result beyond the tasks and output forms actually tested.

Judge robustness across configurations and exceptions, not just the macro
average. In the cited experiments the gold-versus-random gap was usually small
across model sizes, inference modes, prompt counts, and templates, but some
dataset-model pairs showed materially larger losses. That supports “often
unnecessary for most observed gain” rather than “labels never matter.”
