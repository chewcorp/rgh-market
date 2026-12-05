---
type: concept
title: Aggregate Navigator
description: Tooling that transparently redirects a query written against the base star to the smallest aggregate fact table that can still answer it.
sources:
  - title: "The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling, 3rd Edition"
    resource: "The Data Warehouse Toolkit (Kimball, Ross), 3rd ed., ch. 2"
  - title: "Star Schema: The Complete Reference"
    resource: "Star Schema: The Complete Reference (Christopher Adamson), ch. 15"
---

Unlike a database index, an [aggregate fact table](aggregate-fact-table.md) doesn't achieve invisibility for free — it needs both queries rewritten to use it and ongoing maintenance to stay in sync with the base star, and nothing forces either automatically. Tooling addresses these two gaps separately: an **aggregate navigator** handles query redirection; **[aggregate generation](aggregate-generation.md)** handles building and maintaining the rollup tables or cubes.

An aggregate navigator intercepts a query written against the base star and transparently redirects it to the smallest aggregate that can still answer it (identifying candidates from stored aggregate/grain metadata, and picking among them by comparing fact-table row counts), returning results as if the base star had been queried directly. The user or application sees only a logical view of the base star; the navigator's physical view includes aggregates too. This can live in the reporting tool, in the DBMS itself (often called query rewrite), or in an intermediary — and some BI tools generate aggregate-aware SQL directly rather than rewriting base SQL. It's what makes it possible to add or remove an aggregate later without revisiting every report that might benefit from it, provided the rewriting genuinely happens at query execution time rather than being baked into a report at design or compile time (tools that bake the rewrite in at compile time break when aggregates change, same as hand-written aggregate-aware queries).

A navigator that operates at true runtime can also unlock further capabilities not all tools deliver:

- **Changing aggregates at will** — aggregates can be added or removed without revisiting existing reports, since the navigator consults up-to-date metadata at execution time.
- **Placing aggregates online/offline** — a runtime navigator can stop directing queries to a specific aggregate while it's being rebuilt (queries fall back to slower alternatives) and resume once it's back online, via a DBA-facing online/offline control.
- **Heterogeneous databases** — navigation can redirect a query to a different physical database, a different vendor's database, or even translate into a different access language — including redirecting SQL to an [olap-cube](olap-cube.md).
- **Heterogeneous front ends** — ideally a navigator serves any front end (BI tool, reporting tool, command-line SQL) uniformly; navigators built into one specific front-end tool typically can't serve others, and running multiple front-end tools each with its own navigator configuration adds redundant setup work.

Without a navigator, choosing which of several available aggregates (or the base star) best answers a given query — the one with the fewest fact-table rows among those still holding the needed dimensionality — falls to whoever writes the query. This is manageable for an experienced developer working from schema and size documentation, but is described as "bewildering" for less experienced or ad hoc users, especially once a report's dimensions change mid-analysis and invalidate whichever star was originally chosen. The two manual mitigations both trade something away: restrict aggregate access to trained developers so end users never face the choice (but then get no aggregate benefit at all), or expose aggregates to trained developers only (but every report then becomes hard-coded to a specific aggregate, needing rework whenever a better-fit aggregate is added or an existing one is retired).

Separate from navigation, an aggregate need not match a query's exact grain to help it — as long as it holds the dimensionality a query needs (or finer), the DBMS can further summarize the aggregate's own rows at query time and still capture most of the precomputation benefit. Because no single aggregate can serve every query, multiple aggregates typically pre-summarize the same base star across different dimension combinations rather than as successive levels of one summarization chain, maximizing how many queries benefit. Some queries can never be served by any aggregate at all — anything that needs access to genuinely granular detail (filtering order lines by an individual line's dollar value, say) must still hit the base star, though having aggregates in place for other queries still indirectly helps by freeing up shared system resources.
