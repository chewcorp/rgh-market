---
type: concept
title: Active Design Review with Tasks
description: >
  Reviewers verify documentation by performing concrete stakeholder tasks
  against it, not by passively receiving a presentation of it.
sources:
  - title: "Documenting Software Architectures: Views and Beyond"
    resource: "Documenting Software Architectures: Views and Beyond (Clements, Bachmann, Bass, Garlan), ch. 11"
---

# Active Design Review with Tasks

A documentation review is not a presentation the author gives and the audience
nods through. It is an exercise: reviewers get a concrete problem to solve —
questions or tasks constructed from anticipated stakeholder use — and must
solve it using only the evidence in the documentation. Where they cannot, the
documentation fails, even if it reads well.

The setup follows from that premise:

- **Establish purpose, scope, and participants** from the stakeholders whose
  intended tasks define fitness: a document is correct, complete enough,
  consistent, and understandable *for* someone's work, not in the abstract.
- **Build question sets from stakeholders and quality goals** — context and
  boundary, elements and relations, interfaces, notation, consistency across
  views, requirements traceability, quality-attribute reasoning, rationale and
  decisions, maintainability of the document itself.
- **Inspect individually and collectively** with the questions driving
  preparation, so reviewers arrive with answers attempted rather than opinions
  formed.
- **Record issues with owners and dispositions, and follow up to closure** —
  the same disposition discipline as
  [review comment resolution conventions](review-comment-resolution-conventions.md),
  applied to document findings.

The task constraint is what makes ambiguity and omission surface before they
become design or integration failures: a reviewer asked "could you implement
module X from section 3 alone?" either can or cannot, and the answer is
checkable. Collect independent positions before convening via
[pre-review independent homework](pre-review-independent-homework.md).
