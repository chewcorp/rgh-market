---
type: concept
title: Clickstream Session and Page-Event Grains
description: The paired session-grain and page-event-grain fact tables for clickstream analysis, with entry-page, degenerate session ID, and distinctly named seconds facts.
sources:
  - title: "The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling, 3rd Edition"
    resource: "The Data Warehouse Toolkit (Kimball, Ross), 3rd ed., ch. 15"
---

Clickstream source data is stateless, anonymous page-retrieval events from
unsynchronized web servers (plus referrer, ISP, and search-engine feeds),
so session and visitor identity must be constructed: session IDs from
persistent cookies (most reliable) with session-cookie plus host/time
collation as fallback, and cookie-based identification that tracks a
computer rather than a person. The dimensional design is a deliberate
two-grain pair — a practical exception to "always start atomic," since
100M daily page fetches may collapse to 20M sessions:

- **Session fact table** (one row per completed session): calendar date,
  time of day, customer, entry page, session, and referrer dimensions; facts
  for session seconds, pages visited, orders, units, and dollars. The entry
  page paired with the referrer explains how and why the customer arrived (a
  fuller design adds an exit-page role). No product-oriented causal
  dimension belongs here — causal factors are multivalued across a
  multi-product session — though a broad market-conditions causal dimension
  affecting all products fits. Session seconds must absorb undetectable
  session ends (typed URL, walkaway, closed browser) with a small nominal
  final-step value so analysis is not distorted.
- **Page-event fact table** (one row per page event in the session;
  graphical-element micro-events discarded below Yahoo!/eBay scale): adds
  the event dimension, a degenerate session ID (a content-free unique
  identifier grouping a session's page events and linking back to the
  session table), [step dimension](step-dimension.md) roles (overall,
  purchase-subsession, abandonment-subsession — constraining the purchase
  role to step 1 isolates successful-purchase starting pages), product plus
  promotion for causal demand analysis, and page seconds for the gap to the
  next event. Units and dollars ride along mostly zero/null so behavior
  never needs an expensive revenue join — and page seconds is deliberately
  named distinct from session seconds so the two non-equivalent measures are
  never summed together, an instance of [conformed-facts](conformed-facts.md)
  discipline (page seconds for a session should sum to its session seconds).

Both tables carry **two date/time role pairs** — one in uniform GMT/UTC for
cross-server synchronization, one in visitor-local wall-clock time (a second
role-playing foreign key, not a customer-dimension timezone attribute, since
offsets shift with daylight saving) — using full timestamps rather than a
time-of-day dimension, which carries few attributes at second grain but
still permits direct arithmetic across day boundaries. The page dimension
itself is one row per distinguishable page *type/function* (descriptive
codes embedded by page developers into optional log fields), not per dynamic
instance; the session dimension diagnoses session outcome at a higher grain
than the degenerate session ID; the event dimension names what happened
(open, refresh, click, enter data); and the referral dimension carries the
referring URL plus a cleaned search specification. Common summaries
(monthly visits/revenue by demographic) get an
[aggregate fact table](aggregate-fact-table.md) on shrunken conformed
rollups at a fraction of the base size.
