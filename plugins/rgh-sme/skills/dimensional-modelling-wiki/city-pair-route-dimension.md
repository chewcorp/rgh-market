---
type: concept
title: City-Pair Route Dimension
description: A separate route dimension carrying directional and nondirectional city-pair attributes, used when origin and destination roles are too large to combine.
sources:
  - title: "The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling, 3rd Edition"
    resource: "The Data Warehouse Toolkit (Kimball, Ross), 3rd ed., ch. 12"
---

Business users analyzing journeys want city-pair attributes: the distance
between two airports and the city-pair type (domestic, trans-Atlantic,
etc.). With separate origin and destination
[role-playing dimension](role-playing-dimension.md) references, even a simple
query like "total activity between SFO and DEN regardless of direction" is
awkward — and there is no standard nondirectional label ("SFO-DEN" vs.
"DEN-SFO" vs. "San Fran-Denver"), so letting each report invent its own
label embeds inconsistent naming in BI code instead of storing it once for
standardized reuse.

Unlike small correlated roles (see the class-of-service exception in
[role-playing dimension](role-playing-dimension.md)), airport roles have far
too many values to combine origin, destination, and route attributes into
one table — the Cartesian product of airport pairs, each carrying a couple
dozen origin and destination attributes, is impractical even though in
practice airlines fly only a fraction of all pairs. The resolution is a
**separate city-pair route dimension** on the fact table alongside the two
airport roles, carrying the directional route name, the nondirectional route
name, the route type, and the distance.

A [bridge table](bridge-table.md) for origin/destination keys is explicitly
rejected here: although origin/destination is technically many-to-many, each
fact row has exactly one origin and one destination, so the relationship is
cleanly represented by the fact table's own two foreign keys with no
multivalued structure needed.
