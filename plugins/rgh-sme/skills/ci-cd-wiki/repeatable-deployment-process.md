---
type: concept
title: Repeatable Deployment Process
description: >
  Deployments must use the exact same automated mechanism regardless of target
  environment, so that a deployment to production exercises a path already
  proven by every earlier deployment to test and staging environments.
sources:
  - title: Continuous Delivery
    resource: "Continuous Delivery: Reliable Software Releases through Build, Test, and Deployment Automation (Humble, Farley), ch. 1, 5"
  - title: The DevOps Handbook (2nd ed.)
    resource: "The DevOps Handbook: How to Create World-Class Agility, Reliability, and Security in Technology Organizations (Kim, Humble, Debois, Willis, Forsgren), ch. 12"
---

# Repeatable Deployment Process

If dev, test, staging, and production are deployed to using different scripts
or manual procedures, then every deployment before production is exercising a
different — and therefore untrustworthy — path. Using identical deployment
automation for every environment means that by the time a build reaches
production, its deployment mechanism has already been run successfully dozens
or hundreds of times against earlier environments in the
[deployment pipeline](deployment-pipeline.md), so the production deployment
itself carries little incremental risk.

This depends on [configuration injection](configuration-injection.md) to
supply the environment-specific values the identical script needs, and pairs
with [smoke testing](smoke-test.md) every such deployment to catch the cases
where an environment difference still causes a problem despite the shared
mechanism.

## Deployment rehearsal through daily use

When development teams integrate continuously into test environments but
production releases happen rarely through a different team and different
procedure, production deploys are practiced in the highest-risk context
least often — the "game team" metaphor: daily practice in low-risk
environments, but the production "game" only twice a year on a field that
often differs materially (security controls, load balancers, storage) from
where practice happened.

Fixing this means one team owns *all* environments and runs the *same*
automated deployment to dev, test, and production on a frequent cadence.
CSG International's shared-operations approach deployed to production every
14 weeks but rehearsed the identical mechanism daily in lower environments —
by production release time the path had effectively been exercised ~100 times,
cutting deployment lead time from 14 days to 1 day and production incidents
by 91%. Making non-production environments maximally similar to production
(including restricted security and load-balancer topology) forces
architecture changes that survive production constraints early, rather than
surprising the team at release time.
