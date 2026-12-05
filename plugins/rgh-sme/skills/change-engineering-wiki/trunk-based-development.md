---
type: concept
title: Trunk-Based Development
description: >
  Integrating every change into the mainline at least daily, instead of on
  long-lived feature branches, keeps merge risk low and is a precondition
  for continuous delivery.
sources:
  - title: "Refactoring (2nd ed.)"
    resource: "Refactoring: Improving the Design of Existing Code (Fowler, Beck), ch. 2"
  - title: "Software Engineering at Google"
    resource: "Software Engineering at Google (Winters, Manshreck, Wright), ch. 26"
  - title: "Software Engineering at Google"
    resource: "Software Engineering at Google (Winters, Manshreck, Wright), ch. 16"
---

# Trunk-Based Development

**Velocity is a team sport**: as teams grow, the antipattern is a subteam
branching off the shared codebase to avoid stepping on others — that
defers integration pain and makes culprit-finding harder later. The
preferred model is continued development at head in a shared codebase,
backed by CI testing, automatic rollbacks, and culprit finding.

The [one version rule](one-version-rule.md) reinforces this: long-lived dev
branches re-introduce choice — a team's branch-only component means
depending on it is depending on a branch, not trunk. The fix is commit new
work to trunk, gate it at runtime until ready ([feature flag blast radius
isolation](feature-flag-blast-radius-isolation.md)), and use visibility
restrictions or coexistence-by-design rather than a parallel branch. DORA
research (*Accelerate*) finds a predictive relationship between trunk-based
development and high-performing organizations; at Google-scale only a
handful of teams maintain long-lived dev branches, almost always for unusual
data-at-rest or API compatibility-over-time requirements — deliberately rare
and expensive.

**Release branches** with limited cherry-picks remain common for monthly
cadences or shipped devices where the field version must be known exactly —
keep cherry-picks minimal and don't plan to remerge with trunk. DORA research
finds release branches practically absent in the highest-functioning
organizations with [continuous deployment vs continuous
delivery](continuous-deployment-vs-continuous-delivery.md) — easier to fix
and redeploy from trunk for digital products; tangible shipped products still
need field-pinned snapshots. Release branches are benign when abandoned after
support ends rather than merged back — unlike dev branches, the technology
isn't the problem, the usage pattern is.

**Dev branches** in the pre-CI era protected trunk stability but are
inherently misguided today: the same commits merge eventually; small merges
by the authoring engineer beat batched merges by someone else; isolating
regressions is harder when many changes land in one large merge. Long-lived
isolated branches make coordination expensive, and orgs often misdiagnose
"merges are risky" as a reason to slow down — adding Build Master roles and
merge-strategy meetings — instead of fixing root causes ([build quality
in](build-quality-in.md), CI, code review). Non-merging teams repeatedly re-
sync and retest — pure overhead. Uncommitted local work is conceptually a
branch too; at scale, tracking every engineer's open files to coordinate
refactors doesn't scale.

Large-scale changes tooling depends on trunk too: codebase-wide refactors on
trunk are already major; an unbounded hidden dev-branch population needing
the same refactor would be unsustainable.

Long-lived feature branches create a form of change risk that is easy to
underestimate: integration pain grows faster than linearly with branch age,
because version-control tooling only detects *textual* conflicts, not
*semantic* ones — for example, a rename or signature change on one branch
silently breaking a caller on another branch that never touches the same
lines. A branch that is four weeks old can be more than twice as hard to
integrate as one that is two weeks old, purely from this compounding
semantic drift between the branch and a moving trunk.

Trunk-based development avoids the problem at its source: every developer
integrates with the mainline at least once a day, so no branch lives long
enough to accumulate much semantic drift. Incomplete work that isn't ready
for users is hidden with a feature flag rather than isolated on a branch —
see [feature flag blast radius isolation](feature-flag-blast-radius-isolation.md).
Short-lived branches (hours, not weeks) are still compatible with this
practice; what matters is integration frequency, not the absence of
branches per se. A long-lived branch is only really justified for a
low-trust context (e.g., an open-source project integrating infrequent,
unfamiliar contributors) where the review overhead of frequent integration
isn't available.

Trunk-based development is what makes [working in small batches](working-in-small-batches.md)
possible at the code-integration level, not just the release level, and it
is a load-bearing precondition underneath [continuous deployment vs.
continuous delivery](continuous-deployment-vs-continuous-delivery.md): a
pipeline can't keep trunk always releasable if trunk itself only merges
large, infrequent, semantically-drifted branches. For a large change that
cannot land as one small commit without breaking trunk, [branch by
abstraction](branch-by-abstraction.md) decomposes it into a sequence of
small trunk commits instead of a long-lived branch.
