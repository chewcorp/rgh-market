---
type: concept
title: LLM Judge Rubric Calibration
description: >
  Model-graded evaluations of open-ended work need groundedness, coverage, and source-quality checks with rubrics frequently recalibrated against expert human judgment.
sources:
  - title: Demystifying evals for AI agents
    resource: "Demystifying evals for AI agents (Anthropic), Evaluating research agents"
  - title: Observability Engineering
    resource: "Observability Engineering, 2nd ed. (Majors, Fong-Jones, Miranda), ch. 21"
---

Research quality cannot be unit-tested — "comprehensive" or "well-sourced"
depends on context — so combine grader types: **groundedness** checks (claims
supported by retrieved sources), **coverage** checks (key facts a good answer
must include, defined per task), and **source-quality** checks (authoritative
sources consulted, not merely first-retrieved). Exact match works only for
objectively-answered lookups.

Because synthesis quality is partly subjective, LLM rubrics drift from human
standards unless **frequently calibrated against expert human judgment**.
Automated judges catch pass/fail but miss the *why* — human review of samples
surfaces failure modes (e.g. confidently acting on imputed meaning that was
never given) that become targeted eval cases. Generic public benchmarks can
mislead the same way: an application may score well generally while failing its
actual users; only task-specific telemetry plus evals reveal real performance.

Run the production-to-eval flywheel: promote real production traces directly
into eval fixtures, prune stale fixtures, and feed production failures back as
regression tests (a rejected AI proposal's inputs become tomorrow's golden
dialog). Track eval pass rate as an SLI and rerun evals against history after
every change — expect a sharp score drop on first exposure to real usage
(Observability Engineering, 2nd ed., ch. 21).
