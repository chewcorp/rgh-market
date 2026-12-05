---
type: concept
title: Host Firewall Policy
description: >
  Default-deny inbound host firewalls that allow only required ports and
  protocols reduce self-inflicted exposure when a service is bound too
  broadly or left running by mistake.
sources:
  - title: Ansible for DevOps
    resource: "Ansible for DevOps (Geerling), ch. 10, Server Security and Ansible"
---

# Host Firewall Policy

A bank vault has few doors; a server should expose few ports. Host
firewalls (iptables directly, or front ends such as `ufw` on Debian/Ubuntu
and `firewalld` on Fedora/RHEL) enforce which inbound and outbound traffic
each machine accepts, independent of what individual daemons happen to be
listening.

Sound policy shape:

- **Default deny inbound** — block everything, then explicitly allow only
  the TCP/UDP ports the host's role requires (e.g. 22 for admin SSH, 80/443
  for a web tier, 123/udp for NTP).
- **Default allow outbound** is common for client workloads, but review
  whether egress should also be restricted for sensitive roles.
- **Do not open ports "just in case"** — port 25 without an SMTP relay role,
  or a debug port left from a one-off session, is
  [attack surface](attack-surface-minimization.md) you pay for forever.

This is the per-host instance of
[network exposure misconfiguration](network-exposure-misconfiguration.md):
whitelisting who can reach a port complements asking whether the port should
exist at all. Cloud security groups and external firewalls apply the same
logic at the perimeter; host firewalls still matter for defense in depth
when an internal host is mis-scanned, when a process binds unexpectedly, or
when an attacker already has a foothold and is probing laterally.

Operational caution: firewall changes can lock you out of remote admin
access. Apply through configuration management with a tested rollback path,
and verify rules (`ufw status verbose`, `firewall-cmd --list-all`, or
equivalent) before closing the session that made the change. Permanent rule
sets on some platforms require both immediate and persistent application —
know your tooling's semantics so a reboot does not silently reopen the
network.

Host firewall policy stacks with [mandatory access control](mandatory-access-control.md)
and patched software as layers in [defense in depth](defense-in-depth.md):
each addresses a different way a compromise spreads after the first mistake.
