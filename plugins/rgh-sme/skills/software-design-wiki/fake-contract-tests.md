---
type: concept
title: Fake Contract Tests
description: >
  Run one shared public-interface suite against both a fake and its real
  implementation to detect behavioral drift.
sources:
  - title: "Software Engineering at Google"
    resource: "Winters, Manshreck, and Wright, ch. 13"
---

A fake is production-adjacent test infrastructure whose usefulness depends on
continued [contract fidelity](fake-contract-fidelity.md). Express reusable
behavioral cases solely through the public interface and execute them against
both implementations. The real run may be slower and can remain in the owning
team's validation path; consumers use the fast fake run.

This makes API evolution expose drift once at the fake's owner instead of as
silent false confidence across every consuming test.
