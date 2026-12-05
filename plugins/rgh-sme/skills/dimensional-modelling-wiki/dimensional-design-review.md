---
type: concept
title: Dimensional Design Review
description: How to run a midstream review of a drafted dimensional model, from attendee homework through the bus-matrix-first walkthrough to the three review audiences.
sources:
  - title: "The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling, 3rd Edition"
    resource: "The Data Warehouse Toolkit (Kimball, Ross), 3rd ed., ch. 11, 18"
---

A design review steps into a project midstream and audits a drafted model
against review checklists — business-requirements vs. source-reality
balance, process (not report) focus, lowest-grain granularity, single
[grain](grain.md) per fact table with uniform-grain additive facts, no text
in fact tables, single-valued dimensions with denormalized hierarchies (no
[centipede fact table](centipede-fact-table.md), no routine snowflaking, no
atomic-plus-rollup mixing), an explicit meaningful date dimension per fact
table, [degenerate dimension](degenerate-dimension.md) discipline,
[surrogate keys](surrogate-key.md) throughout, descriptive decodes as
dimension attributes (never in the BI semantic layer), and a conformed
dimension commitment. See
[common dimensional modeling mistakes](dimensional-modeling-mistakes.md) for
the severity-ordered anti-pattern list and
[dimensional design bubble chart](dimensional-design-bubble-chart.md) for the
artifact under review.

**Setup**: invite the right players (modeling team, BI developers for
usability, business-knowledgeable people — but not 25 people); designate a
facilitator who keeps the team on track; agree scope in advance; block
focused full-team time (typically two days, no floating in and out); reserve
one consistent room with a whiteboard; assign homework — each participant
sends their top five concerns/opportunities in complete sentences to the
facilitator beforehand, consolidating input while avoiding groupthink.

**During**: check defensiveness at the door; ban laptops/phones unless
needed; enforce ground rules against side conversations and out-of-scope
spirals; ensure common understanding of the current model first (a dedicated
walkthrough hour if needed); designate a scribe; start from the big picture
— bus matrix, one high-priority process, its grain, then dimensions,
"peeling back the layers of the onion" without deferring hard topics;
remind everyone business acceptance is the ultimate success measure; sketch
sample rows with real values to confirm shared understanding; close with
assignments, due dates, and follow-up. **After**: assign issue ownership,
cost/benefit every improvement into action plans, and re-review every 12–24
months — design change is a sign of success, not failure.

Three audiences validate the model once the design team is confident, each
with the same core arc (bus matrix, then bubble chart, then worksheet
detail): **IT reviews** (team outsiders, source experts, DBAs — preempt
3NF/OLTP instincts with dimensional education rather than debating
disciplines); **core user reviews** (often unnecessary if core users sat on
the modeling team; otherwise IT-review-like at model detail); and the
**broader business user review** (as much education as review — bus matrix
as enterprise roadmap, bubble charts, critical dimensions with drill-path
diagrams, and worked example questions from the requirements document
showing how the model answers them). Small organizations often combine IT
and core user reviews.

A telecom billing review shows the checklist in action: the declared "one
row per bill per month" grain corrected to one row per service line (each
line carries its own metrics, with a service-line dimension added); the
bill dimension — nearly as many rows as the fact table — demoted to a
degenerate bill number with the bill date as a proper date-dimension role;
a snowflaked sales-channel table folded into the sales organization
dimension; a textual rate-plan type code moved from fact to dimension
rollup attribute with decode; service line kept separate from customer,
sales organization, and rate plan (mini-dimensions of the line, not
collapsed attributes, given the line dimension's millions of fast-growing
rows); operational keys replaced with surrogate keys; codes paired with
descriptive names; and a stored year-to-date metric removed in favor of
query-time calculation (see [year-to-date facts](year-to-date-facts.md)).
