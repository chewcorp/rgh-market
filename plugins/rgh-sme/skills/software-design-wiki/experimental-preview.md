---
type: concept
title: "Experimental Preview: Best-Effort Early Access Without Stability Commitments"
description: >
  An experimental preview releases an unstable interface with explicitly no
  guarantees on functionality, stability, or longevity, trading client churn
  risk for early feedback and design influence before the contract freezes.
sources:
  - title: "Patterns for API Design"
    resource: "Patterns for API Design (Zimmermann et al.), ch. 8"
---

A new public interface faces a dilemma: releasing only a finished version
means consumers can't start building until release day, but releasing early
and calling it stable freezes design mistakes into compatibility
commitments. An experimental preview resolves it by offering best-effort
access with no commitments at all — clearly communicated so consumers can
calibrate their investment. The preview typically runs outside the normal
governance process (a sandbox without a service-level agreement, though
still with a draft description), may disappear suddenly or run for a short
fixed window, and may target a closed group of early adopters to bound
support effort.

For the producer, the payoff is early consumer influence over the design
and rapid freedom to change before stabilization — effectively informal
acceptance testing. For consumers, the payoff is early learning and a voice
in the contract they will eventually depend on. The costs are symmetric:
consumers risk losing their integration investment if the preview vanishes
or never stabilizes, wary consumers may simply stay away, the separate
environment adds operational overhead, and every false start becomes
externally visible.

A preview is the weakest support commitment available, so it is a starting
state, not a policy: graduation to production requires a real life-cycle
guarantee such as [two versions in
production](two-versions-in-production.md) or a [limited lifetime
guarantee](limited-lifetime-guarantee.md). And even preview consumers form
dependencies — per [Hyrum's Law](hyrums-law.md), observable preview
behavior *will* be depended on, so the "no commitments" disclaimer limits
legal obligation, not practical breakage, when the preview changes under
its early users.
