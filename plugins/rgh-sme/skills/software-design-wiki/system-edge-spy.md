---
type: concept
title: System-Edge Spy
description: >
  A handwritten edge double can record external commands and expose reusable,
  domain-readable assertions.
sources:
  - title: "Unit Testing Principles, Practices, and Patterns"
    resource: "Khorikov, ch. 9"
---

At a stable system edge, replace framework verification syntax with a small
test-owned spy that records sent values. Give it fluent assertions for the
external contract, such as message count and parsed domain fields, so tests read
as behavior rather than call plumbing.

Keep assertion logic independent of production translation code; otherwise the
test can repeat the same mistake and become tautological. The spy implements
[system-edge verification](system-edge-interaction-verification.md) without
making a production wrapper responsible for proving itself.
