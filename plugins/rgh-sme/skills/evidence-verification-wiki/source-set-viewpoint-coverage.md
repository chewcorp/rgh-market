---
type: concept
title: Source-Set Viewpoint Coverage
description: >
  Individually relevant sources can still form a biased evidence base when retrieval overrepresents a dominant viewpoint or transfers promotional framing.
sources:
  - title: Assisting in Writing Wikipedia-like Articles From Scratch with Large Language Models
    resource: "Assisting in Writing Wikipedia-like Articles From Scratch with Large Language Models (Shao et al.), full paper, pp. 1–27"
---

Grounded generation inherits the defects of what it retrieves. A source can
support its attached claim while the collection omits important positions,
depth, temporal context, or qualifications. Faithful paraphrase can also carry
emotional or promotional language into a document that requires neutrality.

Evaluate the source set as a whole, not only citation-by-citation. Compare its
viewpoint distribution with the claim's scope, seek independent countervailing
sources, and apply [omission detection](omission-detection.md) before treating
retrieval quantity as representative coverage.
