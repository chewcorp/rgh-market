---
type: concept
title: Identifier Uniqueness Scope
description: >
  Define an identifier's uniqueness across resource type, API, organization,
  space, and time rather than assuming every ID is global and permanent.
sources:
  - title: "Patterns for API Design"
    resource: "Zimmermann et al., ch. 6"
---

A pagination cursor may need uniqueness only for one session; a resource name
may need stability across regions and backups; a cross-provider reference may
require a globally namespaced URI. Document the scope, lifetime, format, and
case sensitivity in the API contract.

Do not expose database keys by default: they leak storage coupling, may collide
after integration or restore, and become impossible to replace once clients
persist them.
