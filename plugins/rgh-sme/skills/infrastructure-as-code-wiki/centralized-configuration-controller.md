---
type: concept
title: Centralized Configuration Controller
description: >
  A central service that owns scheduling, access control, and audit for
  configuration runs by modeling organizations, inventories, credentials, and
  launchable job templates instead of letting operators run commands from
  workstations.
sources:
  - title: Ansible for DevOps
    resource: "Ansible for DevOps (Jeff Geerling), ch. 11, Automating Your Automation - Ansible Tower and CI/CD"
---

Once configuration is fully codified, the next maturity step is automating the
automation itself: runs happen on a schedule or trigger, from one place, with a
report — see [applying code from a centralized
service](applying-code-from-a-centralized-service.md) for why a shared instance
must never be applied from a workstation. A centralized configuration controller
is the configuration-management analogue of an [infrastructure delivery
pipeline](infrastructure-delivery-pipeline.md): it pulls playbooks from a source
repo (never a hand-edited local directory), resolves inventory and credentials
itself, and records every run.

The controller's object model separates concerns that a CLI run conflates:
**organizations** scope everything; **inventories** describe target servers;
**projects** point at version-controlled playbook sources; **credentials** hold
machine, cloud, SCM, and secrets-manager logins (including [Vault-backed
variables](handling-secrets-in-infrastructure-code.md)) so operators never see
plaintext; **teams** of users get fine-grained per-object permissions. A **job
template** binds inventory, project, playbook, and credential into the one
object that is actually launched — the launch produces a live-updating run page
with per-host success, change counts, and timing, plus stop, delete, and
relaunch.

Scheduled runs in check (dry-run) mode turn the controller into a drift
detector: reapplying declared state on a schedule without changing anything
surfaces [configuration drift](configuration-drift.md) as a reviewable signal,
which is the scheduled form of [continuous configuration
synchronization](continuous-configuration-synchronization-pattern.md). Keeping
the schedule in check mode separates detection from reconciliation — the job
reports divergence without committing to fix it that same run.

Two features handle nodes the push model reaches poorly. **Provisioning
callbacks** let a newly created instance self-provision by hitting a
per-template URL at boot — a pull-style bootstrap for platform-created servers
that no central poller can reach yet; compare the push/pull trade-off in
[push vs pull server configuration](push-vs-pull-server-configuration.md).
**Surveys** collect per-run parameters through a form, which is a governed
version of passing stack parameters at launch rather than editing code for each
run.
