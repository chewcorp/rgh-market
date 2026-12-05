---
type: concept
title: Host Inventory as Topology
description: How server-configuration tools use a version-controlled host inventory to declare which machines exist, how they are grouped by role and concern, and which cross-cutting sets they belong to.
sources:
  - title: Ansible for DevOps
    resource: "Ansible for DevOps (Jeff Geerling), ch. 7, Inventories"
---

Server-configuration tools that maintain a separate **host inventory** treat it as the declarative definition of infrastructure topology: which machines exist, how they are organized, and which sets a playbook or ad-hoc command should target. A static inventory file lists hosts under named **groups** (square-bracket headings in INI-style inventories, or equivalent structures in other formats) — one group per operational concern such as web tier, database tier, logging, or backup. Playbooks and commands target a group name (`hosts: web`) rather than enumerating individual hostnames, so the same configuration code scales as hosts are added or removed within a tier.

Groups can be nested: a **group of groups** (`:children` in Ansible's INI syntax) lists other group names as members, building cross-cutting sets that cut across service-role groups — for example, an `centos` group whose children are every CentOS-bearing tier group, so a single command can patch all CentOS servers regardless of whether they are web, database, or application hosts. **Group-scoped variables** (`:vars` headings) attach [instance configuration](stack-parameter-design-principles.md) to every host in a group — connection defaults such as SSH user, ports, or tier-wide feature flags — without repeating them on every host line.

This inventory layer is deliberately separate from the configuration code (playbooks, roles, modules): the inventory answers *what exists and how it is organized*; the code answers *what should be true on each kind of host*. A common composition pattern runs a baseline play against `hosts: all` (security hardening, logging agents, firewall rules), then separate plays targeting each tier group with that tier's role set — adequate for simple, maintainable infrastructure before more sophisticated structuring is needed. The same playbook set combined with different inventory files is how [environment separation](environment-vs-stack.md) works in server-configuration tooling: production, staging, and development inventories mirror the same group structure but point at environment-specific hostnames, so one codebase drives every environment.

Dynamic inventories (see [service discovery mechanisms](service-discovery-mechanisms.md) and the [dynamic inventory script contract](dynamic-inventory-script-contract.md)) replace or supplement the static file when hosts are created and destroyed too quickly for hand editing, but the conceptual model — groups, nested groups, group variables — stays the same; only the source of the host list changes.
