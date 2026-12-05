---
type: concept
title: Restorative Just Culture
description: A culture that balances safety, learning, and accountability by focusing on healing, repair, and forward-looking responsibility rather than retribution.
sources:
  - title: "The Field Guide to Understanding 'Human Error'"
    resource: "The Field Guide to Understanding 'Human Error' (Sidney Dekker), ch. 1"
  - title: "The DevOps Handbook"
    resource: "The DevOps Handbook (Gene Kim, Jez Humble, Patrick Debois, John Willis, Nicole Forsgren), ch. 19"
---

Sidney Dekker coined **just culture**: when responses to incidents are seen as
unjust, safety investigations stall, fear replaces mindfulness in people doing
safety-critical work, organizations become more bureaucratic rather than more
careful, and professional secrecy, evasion, and self-protection take root. The
**bad apple theory** — eliminating error by eliminating the people who erred —
is the antithesis of this approach; Dekker's formulation is that human error is
not the cause of troubles but a consequence of the tools and systems people
were given.

A **Restorative Just Culture** shifts the focus of incident aftermath from retribution ("Who broke the rule and how should they be punished?") to learning and repair ("Who was hurt, what are their needs, and who takes responsibility to fix the system?"). 

Five pillars support a restorative just culture:
1. **Ask What is Responsible**: Look at tools, tasks, and system design instead of pointing at [human error as a symptom](human-error-as-symptom.md).
2. **Incorporate "Messy Details"**: Involve peer practitioners who understand real operational trade-offs in [learning reviews](learning-reviews.md).
3. **Adopt Restorative Justice**: Prioritize dialogue, healing, and rebuilding trust over retributive punishment.
4. **Forward-Looking Accountability**: Define accountability as the responsibility to build a safer system going forward, rather than a retrospective penalty.
5. **Provide Second Victim Support**: Establish formal support programs for traumatized practitioners involved in accidents.

A restorative just culture encourages open reporting of mistakes, providing the foundation of psychological safety required for effective [blameless postmortems](blameless-postmortems.md). John Allspaw (CTO, Etsy) framed the operational goal: view mistakes, errors, slips, and lapses with a perspective of learning — engineers who feel safe disclosing mistakes become willing not just to be accountable but enthusiastic about helping others avoid the same error; punishing them disincentivizes disclosure and all but guarantees recurrence.

High-performing organizations deliberately tolerate more production failures as
the price of faster learning and deployment — not because failure is desirable,
but because punishing the people who take calculated risks while moving the
organization forward destroys the innovation that makes incidents recoverable in
the first place. Roy Rapoport (Netflix) noted that elite DevOps performers
deploy far more frequently yet with roughly half the change-failure rate, which
means they necessarily experience more failures overall; Netflix's response to
an engineer who had personally caused two major outages in eighteen months was
to keep them — that same engineer had moved operations and automation forward
"not by miles but by light-years," enabling safe daily deployments.
