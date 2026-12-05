---
type: concept
title: Immutable Infrastructure
description: >
  Immutable infrastructure replaces patching servers in place with building,
  testing, and deploying fresh instances from versioned images while
  destroying the old ones.
sources:
  - title: "Continuous Delivery: Reliable Software Releases through Build, Test, and Deployment Automation"
    resource: "Continuous Delivery (Humble, Farley), ch. 11"
---

# Immutable Infrastructure

Patching a running server changes something whose full history is unknown:
previous manual fixes, drifted configuration, half-applied updates. The
immutable pattern refuses that bargain — servers are never modified in
place, so a change means building a new instance or image from scratch,
testing it, deploying it, and destroying the old instance.

The mechanism is standardized base images: hardened OS configurations and
security patches baked into golden VM templates or container base layers,
rebaked regularly through automated pipelines rather than updated by
logging into hosts. Each deployment then stamps out provably equivalent
replacements instead of nursing existing machines forward.

This is the operational discipline behind [pets versus
cattle](pets-vs-cattle.md): interchangeability only holds when no instance
is precious enough to patch, and rebuilding from versioned definitions is
what [infrastructure as code](infrastructure-as-code.md) is for. It also
removes a whole class of [idempotency](idempotency-in-automation.md)
worries at deploy time — a fresh build from a known image does not need to
handle arbitrary starting states the way an in-place upgrade script does.
