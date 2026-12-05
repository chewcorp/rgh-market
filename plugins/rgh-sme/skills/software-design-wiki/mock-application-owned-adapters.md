---
type: concept
title: Mock Application-Owned Adapters
description: >
  Wrap third-party unmanaged dependencies in an application-owned adapter and
  mock that stable domain-facing boundary rather than vendor types.
sources:
  - title: "Unit Testing Principles, Practices, and Patterns"
    resource: "Khorikov, ch. 9"
---

Tests rarely know a vendor interface well enough to reproduce its complete
contract, and library upgrades can ripple through every direct mock. An owned
adapter exposes only the operations the application uses, in its own language,
and confines vendor change to one implementation.

This is an [anticorruption layer](anticorruption-layer.md) at an unmanaged
system edge. Mock the adapter for interaction tests and separately validate the
adapter against the real library or service.
