---
type: concept
title: Designing Incident Reporting for Learning
description: >
  Reporting systems must fit their domain's pass criteria, standardization,
  visibility, community, and culture — aviation's ASRS and healthcare's NRLS
  show the contrast.
sources:
  - title: "Resilience Engineering in Practice"
    resource: "Resilience Engineering in Practice (Hollnagel, Paries, Wreathall), ch. 17"
---

High safety creates an information paradox: a zero-accident system
loses its traditional learning source (accidents) and must replace it
with frontline reporting of near misses and deviations. Whether that
replacement works is a design question, answered differently per
domain.

Aviation's ASRS (FAA/NASA, 1975) is the benchmark: administered
**independently** of the regulator by NASA for trust; **confidential
but not anonymous** — contacts kept temporarily so analysts can
follow up before de-identifying; **free-text narratives plus
standard fields**, preserving whatever the reporter found relevant;
every report screened by experienced pilots or controllers, with
only a quarter passing to full indexing and urgent hazards
alerted immediately.

The NHS National Reporting and Learning System shows the failure
mode: 700,000+ reports a year yet no actionable learning. Mandated
**anonymity** prevented analyst follow-up; reporters filled
multi-step cause taxonomies they were unequipped to complete —
frontline nurses cannot see distant upstream causes without an
investigation; and reports skewed toward observable physical events
(falls, medications) while complex clinical assessment went
under-reported.

Five domain dimensions govern the choice: **pass criterion** (can
reporters factually distinguish reportable events, or is judgment
required — shifting ambiguous domains toward proactive risk
reporting); **standardization** (aviation's shared scene and tools
stay implicit; unstandardized work must describe scene, tools, and
rationale explicitly); **visibility** (can frontline operators
observe the full sequence, or is it scattered across shifts and
hidden physiology); **community of practice** (homogeneous
professions share language and trust for national schemes;
fragmented micro-communities need localized systems and
multidisciplinary analysts with fast local feedback); and **safety
culture** (mature cultures support named reporting with
investigation; punitive ones need strict confidentiality). Configure
along three continua: outcome focus (accidents toward risks),
descriptive scope (events toward scenes), organizational scale
(local toward national). The throughline for this bundle: reporting
design *is* learning design — see [reported errors as a learning
signal](reported-errors-as-learning-signal.md), [sharp-end leading
indicators](sharp-end-leading-indicators.md), and [cooperative group
norms](cooperative-group-norms-for-learning.md).
