---
type: concept
title: Layer-Relative Observable Behavior
description: >
  A call is observable behavior to its immediate client but an implementation
  detail to clients outside the enclosing layer.
sources:
  - title: "Unit Testing Principles, Practices, and Patterns"
    resource: "Khorikov, ch. 7"
---

Observable behavior forms nested boundaries. A controller entry point and its
externally visible message are behavior to an outside client, while its call to
a domain method is an implementation detail at that level. In a domain-object
test, the controller becomes the client and that same domain method becomes the
behavior under test; calls deeper inside remain implementation details.

Test each layer from the perspective immediately outside it. This applies
[client-goal-defined behavior](client-goal-defines-observable-behavior.md)
recursively and avoids interaction assertions that punch through several
layers at once.
