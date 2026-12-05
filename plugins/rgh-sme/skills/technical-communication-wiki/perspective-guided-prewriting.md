---
type: concept
title: Perspective-Guided Pre-Writing
description: >
  Construct a comprehensive document outline by systematically researching and
  questioning the topic from multiple distinct reader perspectives or roles.
sources:
  - title: "Assisting in Writing Wikipedia-like Articles From Scratch with Large Language Models"
    resource: "Assisting in Writing Wikipedia-like Articles From Scratch with Large Language Models (Shao et al.), full paper, pp. 1–27"
---

Long-form expository and technical writing is best approached as a two-stage process: a pre-writing phase focused on information discovery and outline construction, followed by a drafting and revision phase. In technical communication, a major failure mode is treating a draft as a flat retrieval dump of raw information rather than organizing it around the reader's needs (see [drafting from an outline](drafting-with-outline-first.md)).

### Simulating Diverse Perspectives

To build an outline that covers a topic thoroughly, analyze it through multiple distinct roles, affiliations, or reader perspectives. 

- **Targeted Roles**: Adopting specific personas (such as a system administrator, a budget manager, or an end user) forces the writer to ask targeted, high-utility questions that generic topic-level queries will miss (see [documentation research artifacts](documentation-research-artifacts.md)). For example, evaluating a system's deployment from an operations perspective surfaces questions about monitoring and rollback paths, while an developer perspective focuses on API design and extensibility.
- **Basic Facts baseline**: To prevent niche perspectives from omitting fundamental details, maintain a baseline "basic facts" perspective focusing on essential what/when/where coverage.
- **Iterative Questioning**: Rather than relying on a single set of questions brainstormed upfront, allow questions to evolve iteratively. Answers to initial questions should expose information gaps, which in turn drive follow-up questions.

### The Outline as an Intermediate Artifact

An outline serves as an explicit intermediate artifact that is cheap to construct, evaluate, and rearrange before writing any finished prose (see [sketching competing outlines before committing](sketching-competing-outlines-before-committing.md)). The outline serves three functions:

1. **Proxy for Understanding**: A complete outline verifies that the pre-writing research phase has achieved a comprehensive understanding of the topic.
2. **Retrieval and Structure Control**: It acts as a structural blueprint, ensuring that subsequent drafting is guided by logical boundaries rather than parametric guesses or unsifted source material.
3. **Early Evaluation**: It allows peers, stakeholders, or system models to critique and refine the structure of the document when changes cost almost nothing.
