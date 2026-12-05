---
type: concept
title: Shared Architectural Understanding Across a Team
description: >
  A system's architecture is too important to live only in a few
  specialists' heads — every contributor needs enough shared mental model
  to extend the system without silently diverging from what the team can
  still honestly say the system does.
sources:
  - title: "Working Effectively with Legacy Code"
    resource: "Working Effectively with Legacy Code (Michael C. Feathers), ch. 17"
---

Long-lived systems drift when contributors edit near familiar "hack points" rather than wherever the design intends, because nobody retains a live big picture — or because firefighting leaves no time to rebuild one. A dedicated architect role can work, but only if that person stays embedded in day-to-day change; otherwise the official architecture and the code silently diverge until "the architect's view of the system" and "the programmers' view" are different systems. The blunt corrective: **architecture is too important to be left exclusively to a few people.** When only three of twenty contributors understand the shape of the system, those three burn out keeping everyone aligned — or the other seventeen make changes from unfamiliarity that accumulate into legacy pain.

The communication fix is not more UML for its own sake — diagramming without a shared story is documentation theater — but **distributed literacy**: techniques that let many contributors rehearse, test, and update a simplified honest story of the system together. [Telling the simplest honest story of a system](telling-the-simplest-honest-story-of-a-system.md) is the core exercise; [conversational vocabulary as a documentation diagnostic](conversational-vocabulary-as-a-documentation-diagnostic.md) catches when spoken understanding and written artifacts have drifted apart; [naked CRC for narrated system explanation](naked-crc-for-narrated-system-explanation.md) adds a physical channel when interactions are hard to hold in speech alone.

Design does not "finish" at some milestone after which only implementation matters. Treating design as closed while changes keep landing is a reliable way to make a system worse: new code then lands wherever is convenient rather than where a live, shared model would put it. The same discovery techniques apply whether the system is new or decades old — design is design whenever someone must decide where a change belongs.
