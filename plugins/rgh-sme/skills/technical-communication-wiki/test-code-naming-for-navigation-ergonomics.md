---
type: concept
title: Test Code Naming for Navigation Ergonomics
description: >
  Name and place test code so a developer can move between production
  and test artifacts with minimal friction — alphabetical adjacency and
  predictable prefixes matter more than any particular dogmatic scheme.
sources:
  - title: "Working Effectively with Legacy Code"
    resource: "Working Effectively with Legacy Code (Michael C. Feathers), ch. 18"
---

Test code that proliferates without deliberate conventions becomes indistinguishable from production code at a glance — and indistinguishable means slow to navigate, which means people stop writing tests. The governing criterion is **ergonomics**: how easy is it to move back and forth between a class and its tests while working, not whether a scheme matches someone's aesthetic preference.

**Class naming** should make relationships visible in alphabetical listings. A common pattern names each test class as a variant of the class it tests — either `Test`-prefixed (`TestDBEngine`) or `Test`-suffixed (`DBEngineTest`); suffix forms often place production and test classes adjacent in sorted lists. **Fake** doubles prefix with `Fake` (`FakeAccountOwner`) so all stand-ins cluster together, separate from the production types they subclass. Throwaway test subclasses created for override techniques prefix with `Testing` (`TestingCheckingAccount`) so they cluster separately from both production and ordinary test classes. The exact prefixes matter less than **consistency within the codebase** — see [precise and consistent naming](precise-and-consistent-naming.md) and [maintaining style consistency across a document set](maintaining-style-consistency-across-a-document-set.md).

**Physical placement** trades navigation against deployment size. Keeping tests in the same directories as production code is simplest to navigate, at the cost of shipping test artifacts if build pipelines do not strip them. When deployment size matters, separating test source physically is possible — some language tooling can present split trees as one logical package — but forcing developers to traverse directory trees to reach a test is a **navigation tax** that reliably reduces test writing and slows work. A workable compromise colocates tests for daily development while build scripts exclude test classes from shipped artifacts, which only works if naming conventions make the split mechanically detectable.

Separating tests purely because production and test code "shouldn't live together" without weighing navigation cost is a mistake people can adapt away from — after working with colocated tests for a while, the layout feels normal and the productivity gain is hard to give up.
