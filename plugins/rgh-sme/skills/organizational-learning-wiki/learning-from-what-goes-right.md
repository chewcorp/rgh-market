---
type: concept
title: Learning From What Goes Right
description: >
  Accidents are too rare, dissimilar, and unverifiable to be the main
  curriculum — resilient learning studies everyday success instead.
sources:
  - title: "Architecture for Flow: Adaptive Systems with Domain-Driven Design, Wardley Mapping, and Team Topologies"
    resource: "Architecture for Flow (Kaiser), ch. 11"
  - title: "Resilience Engineering in Practice"
    resource: "Resilience Engineering in Practice (Hollnagel, Paries, Wreathall), ch. 14"
---

**Safety-I** defines safety as the absence of incidents: reactive,
decomposing the system into parts that work correctly or not, finding
and fixing the broken part on error. It struggles where
interdependency, rapid change, and uncertainty make root causes hard
to trace. **Safety-II** defines safety as the presence of effective,
adaptive performance — studying what makes things go right,
resilience, and adaptive capacity, shaped jointly by people, process,
and culture. It aligns with [generative
culture](westrum-generative-culture.md): both promote learning and
adaptation over scapegoating.

The learning-theoretic case is that accidents fail all three
conditions effective learning requires. Learning opportunities must
be **frequent** enough that lessons are not forgotten before reuse;
situations must be **similar** enough in reasons and causes (not just
outcomes) to generalize; and comparable events must recur so lessons
can be **verified** before a major event tests them. Accidents in
safe domains are rare, dissimilar in proportion to outcome magnitude,
and unverifiable — so the efficient curriculum is frequent, ordinary,
successful operations. This is principled, not sentimental: success
and failure arise from the same source, systemic and individual
performance variability.

Two analytic disciplines follow. **Second stories** move past
root-cause search into alternative explanations and deeper
operational dynamics (Woods & Cook). **WYLFIWYF/WYFIWYF** —
what-you-look-for-is-what-you-find, what-you-find-is-what-you-learn —
warns that accident explanations are constrained by initial
assumptions: organizations learn only about dynamics they actively
look for (Lundberg et al.). Learning then feeds the other resilience
capabilities: new ways to respond, monitoring indicators discovered
through practice rather than piled on after each incident, and
realistic models of the future. Pair with [focused event
analysis](focused-event-analysis.md) for the failure half of the
curriculum and [lowering the threshold for weak
signals](lowering-the-threshold-for-weak-signals.md) for where the
two halves meet.
