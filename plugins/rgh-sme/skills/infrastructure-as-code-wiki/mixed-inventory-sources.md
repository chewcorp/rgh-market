---
type: concept
title: Mixed Inventory Sources
description: Combining multiple static inventory files and dynamic inventory executables in one directory so a server-configuration tool merges them into a single host list at apply time.
sources:
  - title: Ansible for DevOps
    resource: "Ansible for DevOps (Jeff Geerling), ch. 7, Inventories"
---

Real infrastructure often spans platforms: long-lived hosts defined in version-controlled static files alongside cloud instances discovered at apply time through [dynamic inventory scripts](dynamic-inventory-script-contract.md). Server-configuration tools that support it let you pass a **directory** as the inventory source rather than a single file; the tool reads every eligible entry in that directory and **merges** static definitions and dynamic script output into one combined inventory for the run.

This is useful when static and dynamic sources each own a distinct slice of the estate — bare-metal or fixed VMs in committed INI files, autoscaled droplets or EC2 instances from provider API scripts — without maintaining one monolithic inventory by hand. The same pattern supports combining scripts for multiple cloud providers in one directory when a system genuinely spans them.

The merge is not forgiving of clutter: tools typically ignore common backup and `.ini` suffix files, but will attempt to parse every other text file and **execute** every executable in the directory. Stray temporary files, editor backups with unexpected extensions, or half-finished scripts left in the directory can break an otherwise valid run — the directory should contain only deliberate inventory sources, kept as clean as the [version-controlled inventory per environment](environment-vs-stack.md) convention expects for static files alone.
