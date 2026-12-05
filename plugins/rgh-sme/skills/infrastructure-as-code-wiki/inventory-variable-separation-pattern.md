---
type: concept
title: "Pattern: Inventory Variable Separation"
description: Keeping a host inventory file focused on architecture and group membership while pushing per-host and per-group configuration values into separate, named variable files.
sources:
  - title: Ansible for DevOps
    resource: "Ansible for DevOps (Jeff Geerling), ch. 7, Inventories"
---

A host inventory's primary job is to declare **topology** — which hosts exist and which [groups](host-inventory-as-topology.md) they belong to. Mixing large amounts of [instance configuration](stack-parameter-design-principles.md) directly into that same file — long inline variable lists per host, or many keys under group `:vars` headings — reduces visibility and makes the architecture harder to read: a host line becomes an unmaintainable wall of key-value pairs, and variable data competes for attention with the grouping structure the inventory exists to express.

The **inventory variable separation** pattern pushes configuration values out of the inventory file into dedicated variable files keyed by hostname or group name, stored in conventional directories (`host_vars/` and `group_vars/`) located next to the inventory file or at the playbook root. A file named after a hostname holds overrides that apply only to that host; a file named after a group holds variables applied to every member of that group. Host-level files override group-level files and other lower-precedence sources for that host alone — the same "specific beats general" layering idea as [stack configuration files](stack-configuration-files-pattern.md), but keyed by infrastructure identity rather than environment name.

Inline inventory variables remain appropriate for one or two connection-related values per host (`ansible_ssh_user`, `ansible_ssh_port`), but anything beyond that belongs in the separated files where diffs are readable, values are searchable, and the inventory itself stays a clean map of *what runs where*. When a playbook or role set targets only one group, putting that group's variables in an included vars file inside the playbook can be simpler; `group_vars` earns its keep when the same roles run against multiple inventory groups and each group needs distinct overrides — exactly the situation [reusable server-configuration modules](server-configuration-code.md) are designed for.
