---
type: concept
title: Forecast Reset after Model Failure
description: >
  When evidence invalidates the source or model underlying a forecast, a deliberate reset can be better calibrated than a sequence of small updates from the contaminated estimate.
sources:
  - title: Superforecasting
    resource: "Superforecasting (Philip E. Tetlock and Dan Gardner), ch. 7"
---

Frequent small revisions work when each observation incrementally informs a
still-valid model. If the forecast jumped because of stale data, a broken
assumption, or a source now shown to be failing, preserving that estimate as the
anchor can make correction too slow.

Return to the last defensible baseline, remove the invalid evidence, and rebuild
the estimate from current inputs. Record the discontinuity and reason rather
than disguising it as ordinary updating. Resume small [likelihood-ratio
updates](likelihood-ratio-updating.md) only after the model is coherent again.
