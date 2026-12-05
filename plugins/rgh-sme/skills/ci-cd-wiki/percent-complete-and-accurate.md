---
type: concept
title: Percent Complete and Accurate (%C/A)
description: >
  The percentage of the time downstream recipients receive work usable as-is —
  without correction, missing information, or clarification — and a value-stream
  quality metric that predicts rework and queue delay as strongly as lead time.
sources:
  - title: The DevOps Handbook (2nd ed.)
    resource: "The DevOps Handbook: How to Create World-Class Agility, Reliability, and Security in Technology Organizations (Kim, Humble, Debois, Willis, Forsgren), ch. 1"
---

# Percent Complete and Accurate (%C/A)

Alongside [cycle time](cycle-time.md) and process time, **percent complete
and accurate** (%C/A) measures value-stream quality: ask downstream customers
what percentage of the time they receive work that is usable exactly as
delivered — no rework, no missing context, no back-and-forth clarification
needed.

Low %C/A shows up in delivery pipelines as defects discovered late,
incomplete handoffs between build/test/deploy stages, and changes that fail
acceptance because requirements or test data were wrong upstream. Improving
%C/A — [building quality in](bring-the-pain-forward.md) at each stage rather
than passing defects downstream — is one of the [Three Ways of
DevOps](three-ways-of-devops.md)'s First-Way practices and directly supports
shorter [cycle time](cycle-time.md) by reducing rework loops.

Use %C/A during [value stream mapping](value-stream-mapping.md) alongside
process-time and queue-time measurements at each stage: a stage with fast
process time but low %C/A is often creating hidden queue time downstream when
its output gets sent back for correction.
