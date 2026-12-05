---
type: concept
title: Wisdom of Independent Crowds
description: >
  Aggregating diverse independent judgments can preserve dispersed signal while canceling uncorrelated individual errors.
sources:
  - title: Superforecasting
    resource: "Superforecasting (Philip E. Tetlock and Dan Gardner), ch. 3"
  - title: "AI Engineering: Building Applications With Foundation Models"
    resource: "AI Engineering (Chip Huyen), ch. 2"
---

Different judges possess partial information and make errors in different
directions. When their estimates are elicited independently and combined, shared
signal reinforces while idiosyncratic error tends to cancel. The best individual
on one question may simply be lucky and need not remain best across questions.

Aggregation depends on diversity, relevant knowledge, and error independence.
Many copies of the same model or judgments exposed to the same anchor do not
create equivalent wisdom. Preserve independence with [judgments before
discussion](independent-judgments-before-discussion.md), then compare the
aggregate with individuals and naive baselines over repeated outcomes.

The same mechanics apply to sampling one model repeatedly: **self-consistency**
takes the most frequent answer across many independent samples (Google used 32
per question for Gemini on MMLU), which suits exact-answer tasks (math,
multiple choice). Selecting best-of-N with a trained **verifier** instead of
voting can match roughly a 30× model-size increase — but oversampling
eventually finds adversarial outputs that fool the verifier, so cap N (Huyen,
AI Engineering, ch. 2).
