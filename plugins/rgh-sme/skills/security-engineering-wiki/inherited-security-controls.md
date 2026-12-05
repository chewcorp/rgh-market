---
type: concept
title: Inherited Security Controls
description: >
  A system design pattern where applications inherit verified security and
  compliance controls directly from the underlying hosting platform, shrinking
  the application's attack surface and audit scope.
sources:
  - title: Accelerate
    resource: "Accelerate: The Science of Lean Software and DevOps (Forsgren, Humble, Kim), ch. 6"
---

# Inherited Security Controls

Inherited security controls (or platform-level control inheritance) is a design pattern that leverages the platform layer to fulfill security requirements, allowing applications built on top to inherit these protections automatically. This approach minimizes the security design burden on developers and significantly reduces the audit scope for individual applications.

## The Leverage of Platform Inheritance

In systems subject to strict regulatory compliance (such as federal FISMA or NIST Risk Management Framework controls), validating every security requirement for a new application can take months. 

Platform inheritance solves this capacity bottleneck:
- **Platform-Level Implementation**: The hosting platform or PaaS (such as Cloud Foundry or Kubernetes) implements and hardens structural controls—such as encryption at rest, centralized audit logging, network segregation, and base container image patching.
- **Control Inheritance**: Because the platform's controls are audited and certified, any application running on the platform inherits those controls automatically. In the `cloud.gov` case study, applications inherited 269 of the 325 required controls directly from the platform, leaving only a small subset of application-specific controls to be reviewed.
- **Reduced Trust Boundary**: By delegating low-level infrastructure controls to the platform, the application's own [trust boundary](cloud-provider-trust-boundary.md) and security reasoning are restricted to its specific business logic and configuration.

## Structural and Security Design Implications

Delegating controls to a shared platform requires careful alignment with secure design principles:

- **Secure Defaults**: The platform must enforce [secure-by-construction frameworks](secure-by-construction-frameworks.md) and secure-by-default configurations so that developers cannot easily bypass or misconfigure inherited controls.
- **Shared Responsibility**: While infrastructure controls are inherited, application teams remain responsible for customer-side configurations (like authorization policies and secure data handling). This boundary is defined by the [cloud shared responsibility model](cloud-shared-responsibility-model.md).
- **Auditability by Design**: The platform should generate standardized, automated compliance evidence (such as audit logs), making compliance verification a continuous byproduct of pipeline operations rather than a manual post-development task.
