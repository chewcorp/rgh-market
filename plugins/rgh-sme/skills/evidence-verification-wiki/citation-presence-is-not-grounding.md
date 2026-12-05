---
type: concept
title: Citation Presence Is Not Grounding
description: >
  A citation makes a claim traceable but does not establish that the cited passage entails the wording, preserves its meaning, or supports the inference being made.
sources:
  - title: Assisting in Writing Wikipedia-like Articles From Scratch with Large Language Models
    resource: "Assisting in Writing Wikipedia-like Articles From Scratch with Large Language Models (Shao et al.), full paper, pp. 1–27"
---

Grounding has separable checks: whether a claim has a citation, whether the
cited passage entails the claim, whether paraphrase preserves the source's
meaning, whether an inference stays within the evidence's scope, and whether the
source is actually relevant to the topic. High citation density can coexist
with failures on any of the later checks.

Audit each layer independently. A verifier should not treat automated citation
recall or entailment as a complete quality score; use
[argument-level verification](argument-level-verification.md) to inspect
relationships among claims and [source authority scope](source-authority-scope.md)
to test whether evidence reaches the specific assertion.
