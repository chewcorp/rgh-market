---
type: concept
title: Deploy-Time Application Test Gate
description: >
  Running the deployed application's own automated test suite as part of every
  deployment to a target host, before that host is considered healthy or
  returned to traffic, so a broken build is caught on one instance instead of
  across the whole fleet.
sources:
  - title: Ansible for DevOps
    resource: "Ansible for DevOps (Jeff Geerling), ch. 9"
---

# Deploy-Time Application Test Gate

A [smoke test](smoke-test.md) confirms the deploy succeeded at the
infrastructure level — process started, port open, database reachable. A
deploy-time application test gate goes further: after placing new code on a
host, run that application's own test suite (`npm test`, `bundle exec rake
spec`, equivalent) before marking the host healthy or re-enabling it at the
load balancer.

In a [rolling deployment](rolling-deployment.md), this gate is what makes
batch-size and abort-on-failure settings meaningful. Deploying a broken
version to every host concurrently takes the entire fleet offline at once;
deploying to a limited batch and running the application's tests as part of
each batch's deploy step stops the rollout when the first batch fails, leaving
the majority of hosts on the previous known-good version.

This is distinct from CI tests that ran earlier in the
[deployment pipeline](deployment-pipeline.md): those validated the artifact
before promotion; deploy-time tests validate that *this specific host* ended
up in a functioning state after the deploy mechanics completed — catching
environment-specific misconfiguration, partial file copies, or dependency
install failures that CI could not see.

Pair with [backward-compatible schema migration](backward-compatible-schema-migration.md)
when schema changes accompany the rollout: rolling back application code is
only safe if the database migration strategy supports old and new versions
running concurrently.
