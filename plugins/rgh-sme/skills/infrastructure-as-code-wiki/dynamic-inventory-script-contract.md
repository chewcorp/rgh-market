---
type: concept
title: Dynamic Inventory Script Contract
description: The executable interface and JSON shape a server-configuration tool expects from a dynamic inventory source, so any language or backing API can populate the tool's host list at apply time.
sources:
  - title: Ansible for DevOps
    resource: "Ansible for DevOps (Jeff Geerling), ch. 7, Inventories"
---

Where a static host list cannot track [ephemeral or autoscaled infrastructure](service-discovery-mechanisms.md), a server-configuration tool can treat an **executable script or plugin** as its inventory source. At apply time the tool invokes that executable, reads structured data from its stdout, and builds an in-memory inventory from the result — the same groups-and-hosts model as a static file, but freshly derived from a cloud API, resource tags, or a custom registry on every run.

The contract is tool-specific but follows a common shape in Ansible and similar systems:

- The tool calls the script with `--list` to retrieve the full inventory in one shot.
- The expected JSON maps group names to objects containing a `hosts` list and an optional `vars` dict (group-scoped variables).
- A top-level `_meta` object with a `hostvars` dict keyed by hostname carries per-host variables for every host in one response. Returning `_meta` up front lets the tool cache all host variables from a single `--list` call instead of invoking the script again per host with `--host [hostname]` — the fallback per-host pattern when `_meta` is omitted.
- The script must be executable (`chmod +x`) and should be smoke-tested by running `./inventory.py --list` (or equivalent) directly and validating well-formed JSON before pointing the tool at it.

Any language that can print JSON and parse CLI arguments can implement the contract; adapting a worked example for production use means replacing static example data with real logic (API calls, database queries, tag lookups) while keeping the JSON shape and argument handling unchanged. A script backed by an application's own metadata API — rather than a cloud provider's API directly — is the host-discovery variant of [integration registry lookup](integration-registry-lookup-pattern.md); the security and hardening requirements for that registry scale with how much automation depends on it.

When several inventory sources must be combined — static files for long-lived hosts plus dynamic scripts for cloud resources — see [mixed inventory sources](mixed-inventory-sources.md).
