---
type: concept
title: SSH Access Hardening
description: >
  Remote shell access should use key-based authentication, forbid direct
  root login, and restrict which accounts may connect — because SSH is
  the front door most host compromises walk through.
sources:
  - title: Ansible for DevOps
    resource: "Ansible for DevOps (Geerling), ch. 10, Server Security and Ansible"
---

# SSH Access Hardening

SSH replaced plaintext remote-access protocols (Telnet, rlogin, rsh) with
encrypted transport and host-key verification on first connect. That
encryption protects credentials and session data in transit, but it does
not by itself stop an attacker from *attempting* authentication — password
auth still invites brute-force and credential-stuffing against a reachable
service.

Baseline hardening for `sshd`:

- **`PermitRootLogin no`** — never allow direct remote login as root; use a
  normal account and escalate with `sudo` (or `su` only when interactive
  root is truly unavoidable). Root login gives an attacker immediate
  highest privilege on success.
- **`PasswordAuthentication no`** — require public-key authentication.
  Even though SSH never sends passwords in cleartext, disabling password
  auth removes the attack surface for online guessing entirely; pair with
  [automated login blocking](automated-login-blocking.md) if password auth
  must remain temporarily.
- **`AllowUsers` / `DenyUsers`** — explicit allow or deny lists for which
  usernames may open SSH sessions, so compromise of one account class does
  not imply every account on the box is reachable remotely.
- **Non-default `Port`** — moving off TCP 22 reduces automated scanner
  noise ("script kiddie" probes). Treat this as obscurity only: it is not
  a substitute for the controls above.

Operational discipline: changing the SSH port or auth settings requires
restarting `sshd`, and any automation (including configuration management)
must stay in sync with the port and key paths it uses to reach the host —
otherwise the next deploy locks you out.

SSH hardening is one layer in a stack that also includes
[attack surface minimization](attack-surface-minimization.md) (close ports
you do not need),
[host firewall policy](host-firewall-policy.md) (limit who can reach SSH at
all), and [least privilege](least-privilege.md) on what each account can
do once connected.
