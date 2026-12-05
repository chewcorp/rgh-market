---
type: concept
title: In-Playbook State Verification
description: >
  Runtime checks baked directly into a configuration run — debug output,
  conditional failure, and multi-condition assertions — with an explicit
  check-mode override for tasks whose registered outputs later steps depend on.
sources:
  - title: Ansible for DevOps
    resource: "Ansible for DevOps (Jeff Geerling), ch. 11, Automating Your Automation - Ansible Tower and CI/CD"
---

External test frameworks prove what converged infrastructure does after the run;
in-playbook verification proves assumptions *during* the run, at the point where
the values are actually in scope. Three primitives cover most needs: `debug`
prints a registered variable or a conditional message; `fail` aborts with a
message when a `when:` condition holds; `assert` aborts unless every condition
in its `that:` list holds, which is terser than an equivalent `fail` for
multi-condition gates. These complement, rather than replace, the broader
[testing of declarative code](testing-declarative-infrastructure-code.md) — they
catch violated preconditions and bad intermediate state before later tasks build
on them, not whether the final infrastructure serves its purpose.

The main subtlety is how these interact with dry-run mode. A dry run suppresses
changes, so any task whose registered output feeds a later conditional produces
nothing — and every downstream check then decides on missing data. Marking such
a producer task `check_mode: no` forces it to execute even in a dry run so the
rest of the run still has real values to verify against. This is the same
dry-run mechanism that doubles as a drift detector and a refactor guard in
[testing declarative infrastructure code](testing-declarative-infrastructure-code.md):
useful precisely because it runs the real logic path, which is also why tasks
on that path sometimes need an explicit exemption.

Static validation sits one layer below all of this in [progressive
testing](progressive-testing-for-infrastructure.md): a syntax check over all
includes catches malformed code before anything runs and belongs in CI and as a
pre-commit hook, while a linter enforces team standards on deprecated or
inefficient constructs. The `--diff` flag adds line-level detail to a dry run
but can flood output on large fleets, so it is a diagnostic tool for focused
runs rather than a default for scheduled verification.
