---
type: concept
title: Pairwise Chained Integration Tests
description: >
  Decompose a long user journey into smaller pairwise integration tests
  linked through persisted outputs instead of one enormous end-to-end test.
sources:
  - title: "Software Engineering at Google"
    resource: "Software Engineering at Google (Winters, Manshreck, Wright), ch. 16"
---

# Pairwise Chained Integration Tests

At scale, a graph of N interconnected services grows combinatorial or
exponential distinct execution paths — exhaustive end-to-end coverage
doesn't scale even when each path's test is valuable.

**The smallest possible test** principle: even for integration coverage,
prefer a handful of large tests over one enormous one. Test scope couples
to [SUT hermeticity vs fidelity](sut-hermeticity-vs-fidelity.md) scope —
shrinking the SUT shrinks the test.

For journeys spanning many internal systems, **chain** tests without
chaining execution directly:

1. Run a smaller integration test for one hop.
2. Persist its output to a data repository.
3. Use that artifact as the next test's input.

This yields pairwise coverage of the overall scenario with parallelizable,
maintainable tests instead of a single fragile mega-test.

Pair with [low fidelity double compounding](low-fidelity-double-compounding.md)
— fewer simultaneous low-fidelity doubles in one test reduces compounded
miss probability — and [large test developer
friction](large-test-developer-friction.md) for scheduling across
[presubmit vs postsubmit test gating](presubmit-vs-postsubmit-test-gating.md).
