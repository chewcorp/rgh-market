---
type: concept
title: Migration Specification Contract
description: >
  First-class specification artifacts — compatibility rules, dependency matrices, and automated verification commands — that bound autonomous agent behavior and calibrate human trust during codebase migrations.
sources:
  - title: "SDAD: Spec-Driven Agentic Development for the AI-Native SDLC"
    resource: "SDAD: Spec-Driven Agentic Development for the AI-Native SDLC (Vu Hung Nguyen, Thanh Nguyen), ch. 5"
---

Large-scale codebase modernizations and framework migrations automated by LLMs achieve substantial labor reductions (models generating up to 70–75% of code edits), but the primary bottleneck shifts from syntax generation to governance and trust calibration. Without formal bounds, stochastic agents introduce subtle behavioural regressions across complex dependency graphs.

Treating migration requirements as first-class **specification contracts** establishes an explicit, shared definition of "done" between human directors and autonomous agents. These contracts encompass:
- **Compatibility rules and invariants** — explicit declarations of language version constraints, API deprecation targets, and backwards-compatibility guarantees that must not be broken during transformation.
- **Dependency matrices** — structural mappings identifying migration order across packages, isolating leaf components from core shared libraries to prevent cross-module churn.
- **Automated verification commands** — machine-executable build, test, and type-checking scripts that agents must execute and satisfy before proposing changes for human review.

Formalizing migration criteria into explicit artifacts allows human engineers to act as directors (scoping, prompting, and sequencing tasks) and reviewers (vetting against project invariants), while preventing the [ambiguity tax](ambiguity-tax.md) from causing multi-file regressions during large-scale refactoring passes.
