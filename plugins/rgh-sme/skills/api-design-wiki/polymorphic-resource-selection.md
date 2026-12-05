---
type: concept
title: Polymorphic Resource Selection
description: >
  Unify subtypes as one resource when clients need the same lifecycle operations
  and naturally list the variants together.
sources:
  - title: "API Design Patterns"
    resource: "Geewax, ch. 16"
---

Shared attributes are insufficient reason for wire polymorphism. The decisive
test is behavioral: standard methods must mean the same thing across variants,
and a mixed collection must be useful—for example, interleaving text, image,
audio, and video messages by creation time.

Keep superficially similar types separate when creation, access, ownership, or
lifecycle differ. A polymorphic contract is difficult to unwind once clients
depend on the common collection.
