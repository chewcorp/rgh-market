---
type: concept
title: Fake Contract Fidelity
description: >
  A fake must preserve the real implementation's observable API contract and
  fail explicitly on unsupported behavior.
sources:
  - title: "Software Engineering at Google"
    resource: "Winters, Manshreck, and Wright, ch. 13"
---

A useful fake returns the same contractually valid outputs and state changes as
the real dependency for supported inputs. It need not reproduce physical
properties such as disk latency or an unspecified hash value, but silently
returning plausible yet impossible results makes every consuming test suspect.

Have the API owner maintain widely shared fakes and run a common
[contract test](fake-contract-tests.md) against fake and real implementations.
Unsupported paths should fail fast rather than imitate behavior incorrectly.
