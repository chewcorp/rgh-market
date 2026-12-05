---
type: concept
title: Blame-Culture Anti-Patterns That Undermine Telemetry
description: In organizations where outages trigger blame rather than diagnosis, teams optimize for "mean time until declared innocent" instead of MTTR — avoiding change documentation, hiding telemetry, and rebooting without root-causing — which directly sabotages the feedback loops telemetry is meant to enable.
sources:
  - title: "The DevOps Handbook: How to Create World-Class Agility, Reliability, and Security in Technology Organizations"
    resource: "The DevOps Handbook (Kim, Humble, Debois, Willis, Forsgren), ch. 14"
---

Two contrasting operational cultures show up clearly in how teams use production telemetry:

- **Reboot-and-blame culture** — when things go wrong, the folk procedure is reboot the server, then the one next to it, then all of them, then blame the developers. Telemetry is treated as evidence that might incriminate someone, not as a tool for understanding what happened.
- **Culture of causality** — high-performing organizations (the Microsoft Operations Framework 2001 study found top-tier performers rebooted servers 20× less often and had 5× fewer critical failures) invest in diagnosing and fixing incidents using production telemetry, linking cause to effect rather than applying ritual restarts.

The blame-culture variant produces a measurable anti-pattern sometimes called **mean time until declared innocent**: how quickly can a team convince others they didn't cause the outage, rather than how quickly can they restore service and learn from the failure. Teams under this incentive structure avoid documenting changes, resist displaying telemetry publicly ([information radiators](self-service-telemetry-access.md) feel threatening), and treat instrumentation as liability rather than investment — the opposite of [closing telemetry gaps from past incidents](closing-telemetry-gaps-from-past-incidents.md).

Telemetry used well supports scientific-method investigation instead: what evidence shows a problem is occurring, what recent changes could have contributed, what hypotheses link cause to effect, and how to prove or fix them — see [systematic troubleshooting process](systematic-troubleshooting-process.md) and [change correlation in debugging](change-correlation-in-debugging.md). The sociotechnical prerequisite is that using telemetry to find the real cause is rewarded over using it to deflect blame.
