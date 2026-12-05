---
type: concept
title: Rugged DevOps
description: >
  An organizational philosophy that treats security as an intrinsic quality
  property owned by all team members, asserting that developers share
  responsibility for active defense against persistent adversaries.
sources:
  - title: Accelerate
    resource: "Accelerate: The Science of Lean Software and DevOps (Forsgren, Humble, Kim), ch. 6"
---

# Rugged DevOps

Rugged DevOps (or DevSecOps) is an evolutionary shift in software delivery culture that rejects the traditional division between development velocity and security defense. Rather than treating security as an external audit step or a downstream gate, it integrates security into the daily work and shared values of the engineering team.

## The Rugged Philosophy

The core tenets of Rugged DevOps derive from the *Rugged Manifesto*, adapted to automated delivery lifecycles:

- **Security as a Quality Property**: Security is not a separate feature or a checklist to satisfy right before release. It is an intrinsic property of software quality, similar to performance, reliability, and maintainability.
- **Shared Responsibility for Defense**: Developers share personal responsibility for defending the systems they build against persistent threat adversaries. This requires moving away from the belief that security is solely the job of a specialized Infosec team.
- **Proactive Threat Awareness**: Engineering teams must be aware of their system's [attack surface](attack-surface-minimization.md) and design defensively from the start, rather than relying on reactive fire-fighting or external penetration testing.

## Operationalizing Rugged DevOps

Transitioning from a gatekeeper model to Rugged DevOps requires shifting the role of the Infosec team and empowering developers:

1. **Infosec as an Enabler**: Instead of performing manual inspections, security experts focus on threat modeling, advising on feature design, and building automated security tools and [secure-by-construction frameworks](secure-by-construction-frameworks.md).
2. **Actionable Feedback Loops**: Security testing is embedded into CI/CD pipelines (such as [static analysis](static-analysis-for-security.md) and [automated testing for security](testing-for-security.md)), providing developers with immediate feedback on vulnerabilities in their own code.
3. **Shared Visibility**: Providing developers with visibility into production security telemetry enables them to see real-world attack patterns and understand how their systems are targeted, reinforcing the culture of shared responsibility.

This cultural alignment directly supports [shift-left security](shift-left-security.md), where resolving defects early prevents downstream bottlenecks and improves overall system resilience.
