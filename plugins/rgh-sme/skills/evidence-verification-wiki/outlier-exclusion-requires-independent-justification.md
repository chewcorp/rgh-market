---
type: concept
title: Outlier Exclusion Requires Independent Justification
description: >
  Removing an influential observation is defensible only when its invalidity or population mismatch is established independently of the desired result.
sources:
  - title: Data Science from Scratch, 2nd Edition
    resource: "Data Science from Scratch, 2nd Edition (Joel Grus), ch. 5"
---

Correlation can change sharply after one extreme observation is removed.
Exclusion is warranted when provenance shows the point is a test account,
measurement error, duplicate, or otherwise outside the defined population—not
merely because it weakens the relationship.

Record the exclusion rule and evidence, report sensitivity with and without the
point where useful, and prefer [precommitted criteria](precommitted-evaluation-criteria.md).
Post-hoc deletion chosen for a cleaner result is a form of
[cherry-picking](cherry-picking.md).
