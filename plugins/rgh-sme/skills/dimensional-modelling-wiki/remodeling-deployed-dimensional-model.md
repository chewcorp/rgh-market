---
type: concept
title: Remodeling a Deployed Dimensional Model
description: The cost ladder for fixing a model already in production, from painless type 1 attribute adds to full reconforming, and when to leave it alone.
sources:
  - title: "The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling, 3rd Edition"
    resource: "The Data Warehouse Toolkit (Kimball, Ross), 3rd ed., ch. 11"
---

Finding a design improvement is easier than deploying it once tables are
built and reports depend on them. Improvements form a cost ladder:

- **New type 1 attribute**: nearly pain-free — overwrite in place going
  forward.
- **New attribute populated only going forward** (history gets a "Not
  Available" placeholder): easy to implement but analytically limited, and
  may be unacceptable to the business.
- **New type 2 attribute with full history**: the robust approach, and far
  more effort than expected — historical dimension rows must be added to
  reflect attribute changes over time, and affected fact rows recast to the
  correct dimension row for their event.
- **Re conforming to newly created conformed dimensions**: the most
  expensive — at minimum every fact row is reprocessed to the conformed keys
  (more if granularity or other major issues exist), plus ripple effects
  across BI reporting and analytic applications that views alone rarely
  absorb without "unpleasant whipsawing."

Weigh cost against benefit explicitly: sometimes the improvement is worth
the pain, sometimes the right move is decommissioning and starting fresh,
and sometimes the right move is leaving a suboptimal structure alone because
costs outweigh benefits. The cheapest moment to remodel is when other change
is already underway — a source-system conversion or BI-tool migration —
since the disruption budget is already spent.
