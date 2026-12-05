---
type: concept
title: Aspect Module Style
description: >
  The aspect module style packages crosscutting concerns into dedicated
  modules so behavior that spans many other modules can be documented and
  changed in one place rather than scattered through decomposition.
sources:
  - title: Documenting Software Architectures
    resource: "Documenting Software Architectures: Views and Beyond (Clements, Bachmann, Bass, Garlan), ch. 2"
---

The aspect module style is a [module view](module-view.md) pattern for
concerns that cut across a [decomposition](decomposition-view.md) — logging,
security, transaction boundaries, or other behavior that would otherwise
appear in many modules at once. Instead of duplicating that behavior in
each module or leaving it implicit, an aspect module packages the concern
and documents how it applies across the rest of the structure.

Documenting an aspect view means naming the crosscutting concern, which
modules it affects, and the mechanism by which the aspect is applied (for
example, explicit calls into an aspect module, framework hooks, or
weaving). Without that, a reader of the decomposition alone cannot tell
where the crosscutting behavior lives or what will change if the concern
is modified. See [crosscutting structure
documentation](crosscutting-structure-documentation.md) for how aspect
modules relate to other views when mappings between structures must be
stated explicitly.
