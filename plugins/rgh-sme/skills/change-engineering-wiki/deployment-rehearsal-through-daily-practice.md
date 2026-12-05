---
type: concept
title: Deployment Rehearsal Through Daily Practice
description: >
  Have one team deploy daily to production-like environments so the rare
  production release becomes the hundredth repetition of a practiced routine
  instead of a first attempt under pressure.
sources:
  - title: "The DevOps Handbook"
    resource: "The DevOps Handbook: How to Create World-Class Agility, Reliability, and Security in Technology Organizations (Kim, Humble, Debois, Willis, Forsgren), ch. 12"
---

# Deployment Rehearsal Through Daily Practice

An infrequent production release fails for a mundane reason: the people
performing it almost never perform it. One team deploys daily to test
environments while a different team releases to production twice a year —
the "practice team" rehearses constantly in low-risk settings while the
"game team" attempts the real thing cold, in a high-risk environment that
differs from every rehearsal (missing production security, load
balancers, storage, realistic data volumes).

The fix has two parts. First, one shared team owns all environments
(dev, test, production) and performs both the daily lower-environment
deploys and the production releases. Every manual step that hurts gets
repeated the next day, which creates relentless pressure to automate it
and fix recurring issues — by production release time the deployment has
effectively been rehearsed a hundred times. Second, make non-production
environments as similar to production as possible, including constraints
(restricted security access, load balancers) and realistic data (schema
changes run daily against sanitized production-scale datasets, not toy
volumes), so each rehearsal actually resembles the performance.

The reported effect at the originating case (CSG International) was a 91%
drop in production incidents and deployment lead time to a hands-off state
falling from 14 days to 1 day. Note the failure mode this does *not* fix:
release quality can improve dramatically while steady-state production
incidents stay flat, because the rehearsal optimizes the change path, not
the operating environment — that remainder is operations work, not
delivery work.

Deploying this way is what makes [decoupling deployment from
release](decoupling-deployment-from-release.md) routine rather than
aspirational: frequent low-risk deploys only stay low-risk if each one
practices the same automated path production uses.
