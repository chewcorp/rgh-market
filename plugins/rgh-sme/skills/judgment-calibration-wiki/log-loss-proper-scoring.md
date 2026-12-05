---
type: concept
title: Log Loss Proper Scoring
description: >
  Log loss scores probability judgments by penalizing confident errors steeply — use it when the probability magnitude itself matters, not just the rank order.
sources:
  - title: "Reliable Machine Learning: Applying SRE Principles to ML in Production"
    resource: "Reliable Machine Learning (Chen, Murphy, Parisa, Sculley, Underwood), ch. 5"
---

**Log loss** (logistic loss) is the scoring rule for outputs treated as actual
probabilities rather than bounded numbers: it sharply distinguishes among
high-confidence predictions (0.99 vs. 0.999 vs. 0.9999), penalizing
more-confident wrong predictions much more heavily. Use it where the magnitude
itself carries stakes — 99% versus 99.99% reliable has huge pricing implications
for a risk model — and avoid it where fine distinctions do not matter to the
use case. Caution: predicting exactly 1.0 or 0.0 and being wrong yields
infinite/NaN values that destroy averages.

Pair with the canary checks: **bias** (sum of predicted vs. observed values
should be ~0, though zero aggregate bias is achievable by terrible models — a
constant-average predictor — so check fine-grained slices too) and
**calibration** (bucket by score decile and compute bias within each bucket;
plots reveal systematic over-prediction on truly-low and under-prediction on
truly-high cases). See [Brier score](brier-score.md) and
[calibration vs resolution](calibration-vs-resolution.md).
