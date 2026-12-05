---
type: concept
title: Automated Login Blocking
description: >
  Monitor authentication logs and temporarily ban source IPs after repeated
  failed login attempts, because brute-force noise against public SSH is
  constant and cheap to automate away.
sources:
  - title: Ansible for DevOps
    resource: "Ansible for DevOps (Geerling), ch. 10, Server Security and Ansible"
---

# Automated Login Blocking

Any internet-reachable server with password-based remote login enabled
attracts a continuous flood of automated login attempts almost immediately
after exposure. The structural responses stack:

- **Remove password auth** — see [SSH access hardening](ssh-access-hardening.md).
  If password guessing cannot be attempted, brute-force volume against SSH
  drops to key-only attacks, which are a different threat model.
- **Block repeat offenders automatically** — tools such as Fail2Ban watch
  auth logs (typically `/var/log/auth.log` or equivalent), count failed
  attempts from a source IP within a time window, and insert a temporary
  firewall ban. Local overrides belong in a `jail.local`-style file rather
  than editing vendor defaults, so upgrades do not clobber your policy.

This control only works if auth logs are actually written and retained —
see [security log design](security-log-design.md). An empty or unmonitored
log gives Fail2Ban nothing to parse and gives investigators nothing after
a successful guess.

Automated blocking is a host-level complement to
[network exposure misconfiguration](network-exposure-misconfiguration.md)
(restrict *who can reach* the login port) and to
[security telemetry visibility](security-telemetry-visibility.md) (fleet-wide
failed-login ratios as an early indicator). It does not replace strong
authentication; it raises the cost of spraying credentials against an
exposed service.
