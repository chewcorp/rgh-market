---
type: concept
title: Information Islands and Single-Point-of-Failure Expertise
description: >
  Fragmented groups that do not share develop incomplete, duplicated, skewed
  knowledge — and experts who always do the work themselves become bottlenecks.
sources:
  - title: "Software Engineering at Google"
    resource: "Software Engineering at Google (Winters, Manshreck, Wright, eds.), ch. 5"
---

When parts of an organization do not communicate or share resources,
**information islands** form and each group reinvents its own way of
doing things. Three costs follow: **fragmentation** (each island holds
an incomplete picture of the whole), **duplication** (each island
reinvents its own approach), and **skew** (each island's approach may
or may not conflict with the others').

Islands breed a second failure mode. A **single point of failure**
arises when critical information lives with one person — often from
good intentions ("let me take care of that for you") that optimize
short-term efficiency at the cost of long-term scalability, since the
team never learns the task. Left running, this hardens into
**all-or-nothing expertise**: a group split between people who know
everything and novices with little middle ground, self-reinforcing
because experts keep doing everything themselves instead of mentoring
or documenting, so knowledge keeps accumulating on the already-expert.

Two adjacent pathologies mark the same terrain. **Parroting** is
mimicry without understanding — copying code or patterns assumed
necessary for unknown reasons. **Haunted graveyards** are places
people avoid touching from fear something will break — avoidance and
superstition rather than blind copying. Both signal knowledge that
never moved through a social channel: compare [tacit knowledge
through storytelling](tacit-knowledge-through-storytelling.md) and
[networks of collaboration](networks-of-collaboration.md), and the
[group norms](cooperative-group-norms-for-learning.md) that make
asking safe enough to dissolve islands.
