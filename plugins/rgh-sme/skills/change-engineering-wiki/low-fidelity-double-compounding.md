---
type: concept
title: Low Fidelity Double Compounding
description: >
  Replacing N real dependencies with low-fidelity test doubles multiplies
  miss probability across the chain — large integration tests need real or
  high-fidelity seams for critical paths.
sources:
  - title: "Software Engineering at Google"
    resource: "Software Engineering at Google (Winters, Manshreck, Wright), ch. 16"
---

# Low Fidelity Double Compounding

Large tests exist partly for **fidelity** — how closely the SUT reflects
production. Production is highest fidelity; every shortcut lowers it.

When service doubles stand in for real dependencies, each double introduces
error ε. Combining N low-fidelity doubles **compounds** miss probability:
two doubles each 90% faithful (10% inaccurate) yield roughly 1 − (0.9 × 0.9)
≈ 19% chance the combined test misses a real interaction bug — and N grows
with system size.

This is why [unit test coverage gaps](unit-test-coverage-gaps.md) from
unfaithful mocks push teams toward larger tests, and why shrinking test
scope via [pairwise chained integration tests](pairwise-chained-integration-tests.md)
and [record replay dependency isolation](record-replay-dependency-isolation.md)
must balance fidelity against [SUT hermeticity vs
fidelity](sut-hermeticity-vs-fidelity.md) cost.

At microservice scale the value of high-fidelity large tests rises in
tandem with their cost — pipeline design chooses where on the curve to
invest for [release candidate regression
testing](release-candidate-regression-testing.md).
