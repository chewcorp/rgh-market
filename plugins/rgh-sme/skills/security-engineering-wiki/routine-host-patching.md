---
type: concept
title: Routine Host Patching
description: >
  Keep OS and installed packages current on a scheduled cadence because
  unpatched known vulnerabilities — not novel zero-days — dominate real
  host compromises.
sources:
  - title: Ansible for DevOps
    resource: "Ansible for DevOps (Geerling), ch. 10, Server Security and Ansible"
---

# Routine Host Patching

Staying current on operating-system and package updates is a baseline host
control, not an optional hygiene task. Large-scale exposures such as
Heartbleed showed how widely a single known flaw in a common library can
spread when routine patching lags. Package managers on major distributions
verify GPG signatures by default — leave that verification enabled,
especially when updates are automated.

Operational pattern:

- **Schedule regular patch windows** and test upgrades on non-critical
  hosts first.
- **Automate where appropriate** — unattended upgrade tooling on
  Debian-family systems, timer-driven automatic install on newer
  RHEL/Fedora (`dnf-automatic`), or equivalent — with explicit policy on
  whether security updates may reboot the machine automatically.
- **Pin deliberately** when a specific package cannot move yet (`apt-mark
  hold`, yum exclude lists), but treat pins as tracked exceptions with
  expiry, not permanent drift.

If automatic reboot after kernel updates is disabled, you need separate
monitoring to know which hosts still require a reboot — otherwise you are
"patched" on disk but still running the vulnerable kernel in memory.

Routine host patching is the steady-state counterpart to
[zero-day vulnerability response](zero-day-vulnerability-response.md):
the latter handles the emergency when a flaw is newly disclosed and hot;
the former prevents the backlog of already-fixed CVEs from being the path
an attacker walks in. It stacks with
[attack surface minimization](attack-surface-minimization.md) (fewer
installed packages means fewer things to patch) and
[defense in depth](defense-in-depth.md) — patching closes known holes;
other layers still matter when patching cannot keep pace or a zero-day has
no fix yet.
