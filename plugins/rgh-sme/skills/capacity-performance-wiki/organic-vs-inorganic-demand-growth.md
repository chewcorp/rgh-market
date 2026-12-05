---
type: concept
title: Organic vs. Inorganic Demand Growth
description: Demand forecasts must model smooth organic traffic growth and inorganic step changes from launches or marketing separately, because the two kinds of growth stress capacity planning in different ways.
sources:
  - title: "Site Reliability Engineering"
    resource: "Site Reliability Engineering (Betsy Beyer, Chris Jones, Jennifer Petoff, Niall Richard Murphy), ch. 1"
---

Demand forecasting models traffic growth against resource constraints, but "growth" is two different phenomena added together:

*   **Organic growth** — the steady, compounding increase in usage from an existing user base and normal adoption. This is the component a trend fit like [the capacity doubling period](capacity-doubling-period.md) captures well: it is smooth enough to extrapolate.
*   **Inorganic growth** — step changes from marketing launches, feature releases, or regional expansions. These arrive as discontinuities a trend fit cannot predict; each one must be estimated individually (calendar of planned launches, expected audience, comparable past launches) and layered on top of the organic trend.

The planning response differs per component. Organic growth sets the baseline provisioning trajectory and the date headroom runs out. Inorganic steps set the size of the discrete capacity jumps needed at specific dates — and because launch-day demand is routinely wrong on the low side, each step should carry its own [safety margin](capacity-headroom-safety-margin.md) rather than relying on baseline headroom to absorb it. Beyond both, provisioned capacity must also cover load spikes, server failures, and regional outages that have nothing to do with demand growth at all — see [N+M redundancy](n-plus-m-redundancy.md) for the failure side of that headroom.
