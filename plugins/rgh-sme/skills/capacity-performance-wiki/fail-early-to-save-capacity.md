---
type: concept
title: Fail Early to Save Capacity
description: Ordering each operation so its likely failure points are checked before its expensive steps run keeps failures cheap, because a failed request otherwise consumes full resources while delivering nothing.
sources:
  - title: "Building Secure and Reliable Systems"
    resource: "Building Secure and Reliable Systems (Adkins, Beyer, Blankinship, Lewandowski, Oprea, Stubblefield), ch. 8"
---

Every failed operation has a cost — a failed upload still burned CPU, memory, and bandwidth setting up the RPC and pushing data — and that cost buys nothing: the computing resources consumed between the start of the operation and its failure are unavailable to every other operation. Under load this waste multiplies, because clients [retry](synchronized-retry-storm.md) failures, so each expensive failure can return as two or three more expensive failures.

The countermeasure is to reason explicitly about *where* in each operation its cost is incurred and to push likely failure checks ahead of the expensive steps:

1.  Identify total per-operation cost (CPU, memory, bandwidth impact, ideally measured during load testing of the API — start with the most frequent or most critical operations).
2.  Determine at which stage each cost is incurred (code inspection, introspection tooling, or instrumenting the code with failure simulation at different stages).
3.  Restructure so higher-cost steps run only once the operation has progressed far enough toward success that failure is unlikely.

Concrete instances of this pattern: validating data-access requests before allocating memory or starting reads/writes; SYN cookies, which avoid allocating connection memory for spoofed TCP requests; CAPTCHAs placed ahead of the most expensive operations to keep automated abuse from reaching them. The server-side complement is lame-duck mode: a server that detects its own declining health keeps serving but signals callers to throttle down, so fewer requests arrive only to fail expensively.

This is the per-operation foundation that [load shedding vs. throttling](load-shedding-vs-throttling.md) builds on: shedding policies need comparable request-cost figures to decide *what* to shed, and cheaper failures mean each shed-or-failed request wastes less of the capacity being protected.
