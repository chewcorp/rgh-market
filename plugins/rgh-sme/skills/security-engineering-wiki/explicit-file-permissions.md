---
type: concept
title: Explicit File Permissions
description: >
  Set owner, group, and mode deliberately on every sensitive file instead
  of defaulting to world-readable or 777, because discretionary permissions
  are the last gate before a process reads secrets on disk.
sources:
  - title: Ansible for DevOps
    resource: "Ansible for DevOps (Geerling), ch. 10, Server Security and Ansible"
---

# Explicit File Permissions

Unix discretionary access control answers: "does this user or group have
read/write/execute on this path?" New accounts and deployment tools often
default to overly broad permissions; the secure posture is to set
`owner`, `group`, and `mode` explicitly on every file a workload needs —
especially configuration files holding credentials or API keys (e.g.
`owner: root`, `group: root`, `mode: 0600`).

Permission digits encode read (4), write (2), and execute (1) per
user/group/other slot. The recurring anti-pattern is chmod `777` to "fix"
access problems: that grants every local user on the host read (and often
write) to the file. The correct fix is usually to set the file's **group**
to match the service account or group that legitimately needs access (e.g.
the web server's group for a shared config directory), leaving other users
denied.

Explicit permissions implement [least privilege](least-privilege.md) at
the filesystem layer. They compose with — but do not replace —
[mandatory access control](mandatory-access-control.md), which can confine
what a compromised process touches even when it runs as an authorized user.
Configuration-managed infrastructure should encode desired modes in the
desired-state definition so drift is corrected on every apply, not discovered
during an incident.

When provisioning accounts, default new users to home-directory-only access
and widen reach only through group membership or controlled
[sudo](least-privilege.md) — not by leaving sensitive paths world-readable.
