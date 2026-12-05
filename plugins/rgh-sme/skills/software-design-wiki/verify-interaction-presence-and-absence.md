---
type: concept
title: Verify Interaction Presence and Absence
description: >
  An external interaction contract includes both required commands and the
  absence of additional unexpected commands.
sources:
  - title: "Unit Testing Principles, Practices, and Patterns"
    resource: "Khorikov, ch. 9"
---

Checking that an expected message appeared does not detect duplicate sends or
unrelated extra messages. Verify the expected payload and count, then assert
that no other calls occurred when the contract requires a closed set of effects.

Apply this only to behaviorally significant external commands under
[system-edge verification](system-edge-interaction-verification.md), not to
internal collaborator traffic.
