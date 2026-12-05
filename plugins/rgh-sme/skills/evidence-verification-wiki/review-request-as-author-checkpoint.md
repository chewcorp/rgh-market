---
type: concept
title: Review Request as Author Checkpoint
description: >
  The act of preparing a change for another person's inspection prompts an author self-check that catches unfinished work before review begins.
sources:
  - title: Software Engineering at Google
    resource: "Software Engineering at Google (Winters, Manshreck, Wright, eds.), ch. 9"
---

Knowing that a peer will inspect the diff creates a brief reflection point:
tests left for later, unclear rationale, or corners cut become salient before
the request is sent. This effect complements deliberate
[author self-verification](author-self-verification.md) but does not replace the
independence of peer review.

Make the checkpoint concrete by previewing the reviewer-visible diff, checking
automated findings, and ensuring the description states what changed and why.
The goal is to conserve reviewer attention for issues the author cannot readily
detect alone.
