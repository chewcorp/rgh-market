---
type: concept
title: Naked CRC for Narrated System Explanation
description: >
  Explain a system's runtime behavior by narrating while laying blank
  index cards on a table — each card an instance, overlapping cards a
  collection — so motion and spatial position carry meaning static
  diagrams cannot.
sources:
  - title: "Working Effectively with Legacy Code"
    resource: "Working Effectively with Legacy Code (Michael C. Feathers), ch. 17"
---

**CRC cards** (Class-Responsibility-Collaboration) were originally written cards listing a class's name, responsibilities, and collaborators — tangible objects a group could argue over, cross out, and move. **Naked CRC** keeps the tangible, conversational spirit but uses **blank** index cards with no writing at all. The presenter narrates how a system behaves while physically laying cards on a table, moving them, overlapping them, and pointing at them to represent objects and their interactions in real time — for example, walking through client/server sessions and a vote manager by placing and sliding cards as each actor appears in the story.

Two guidelines keep the metaphor honest: each card represents an **instance**, not a class abstraction, and overlapping cards represent a **collection** of instances. The claimed benefit is not prettier documentation but **grasp and memory**: motion and spatial position make involved interaction scenarios easier to follow and harder to forget than the same story frozen in a static diagram. This is a presentation and discovery technique, not a substitute for written specs — it helps a team (or a writer preparing to document something) build a shared mental model before anyone commits to notation.

Naked CRC complements [telling the simplest honest story of a system](telling-the-simplest-honest-story-of-a-system.md), which forces verbal simplification until essentials appear; the cards add a physical channel for the same simplification when the scenario involves many interacting parts over time. When the explanation must eventually become a reader-facing diagram, translate only after the naked-CRC session has settled what actually matters — see [using visuals effectively](using-visuals-effectively.md) for the separate discipline of simplifying one idea into a diagram a future reader can load without having attended the session.
