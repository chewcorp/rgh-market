---
type: concept
title: OLAP Cube
description: A multi-dimensional grid of pre-computed aggregations used for rapid query execution.
sources:
  - title: "Designing Data-Intensive Applications"
    resource: "Designing Data-Intensive Applications (Martin Kleppmann), ch. 3"
  - title: "Star Schema: The Complete Reference"
    resource: "Star Schema: The Complete Reference (Christopher Adamson), ch. 3, 16"
---

An OLAP cube (or data cube) is a multi-dimensional array of pre-computed aggregations designed to accelerate query execution in [OLTP vs. OLAP](oltp-vs-olap.md) workloads. It is implemented on a **multidimensional database (MDB)** — the alternative to a relational [star-schema](star-schema.md) for physically implementing a dimensional model, storing precomputed combinations of dimension and fact values so users can study them interactively.

A cube is constructed by grouping and summarizing raw facts across different dimension axes. For example, a three-dimensional cube might aggregate sales by:
$$\text{date} \times \text{product} \times \text{store}$$

### Trade-offs
*   **Query Speed and interactivity:** By pre-aggregating values (such as `SUM` or `COUNT` of sales) along the dimension coordinates, queries requesting point-aggregates return almost instantly without scanning raw event rows. This gives instantaneous feedback as users slice, dice, and drill through the data interactively, unlike a star schema's query-and-response interaction pattern, which issues a fresh SQL query for every change in view.
*   **Expressiveness:** Cubes aren't limited by SQL's expressive gaps — they natively support running totals, rankings, and statistical operations SQL historically lacked, and may offer built-in support for ragged recursive hierarchies (which require a [bridge table](bridge-table.md) in the relational world).
*   **Flexibility:** OLAP cubes lack the granular flexibility of a raw [star-schema](star-schema.md). If an analyst needs to query details not pre-calculated in the cube (e.g., filtering by a specific transaction attribute or custom timestamp), they must fall back to querying the raw [fact-table](fact-table.md) and [dimension-table](dimension-table.md)s.
*   **Scalability:** Storage requirements explode combinatorially as the number of dimensions and their cardinalities grow, limiting a cube's ability to scale to large data volumes; measures taken to control this (fewer attributes, coarser [grain](grain.md)) reduce the cube's benefits in turn.
*   **Access:** Cubes are accessed through often-proprietary interfaces — MDX has gained standard-like acceptance, but the pool of MDX-literate practitioners and MDX-compatible tools is smaller than SQL's.

### Implementation variations

Some MDB products are full DBMS engines managing a cube natively; others embed the cube inside a specific front-end OLAP application; a third style, **ROLAP** (relational OLAP), assembles cube-like slicing and dicing dynamically from queries issued against an ordinary relational database rather than a native multidimensional store. The line between relational and multidimensional technology is fading — many RDBMS products add multidimensional storage as a performance layer, and some tools auto-generate cubes from relational tables or rewrite SQL queries as MDX (or vice versa).

### Deployment considerations relative to a relational star

Kimball's recommended posture: load detailed, atomic data into a [star-schema](star-schema.md) first, then populate optional [olap-cube](olap-cube.md)s from that star — the relational layer is a stable foundation for backup, recovery, and ad hoc SQL access. Additional practical trade-offs when choosing cube versus relational presentation:

- OLAP's historical performance edge over RDBMSs has narrowed with hardware and database advances (appliances, in-memory, columnar stores), but cubes still often offer richer security options (restrict detail while opening summary access) and richer analytic functions beyond SQL.
- Cube data structures vary more across vendors than relational DBMSs do, making cross-tool porting harder.
- Cubes handle [slowly changing dimension type 2](slowly-changing-dimension-type-2.md) changes gracefully in many products but may need reprocessing for other SCD techniques ([type 1](slowly-changing-dimension-type-1.md), [type 3](slowly-changing-dimension-type-3.md), hybrids).
- Cubes handle [transaction fact table](transaction-fact-table.md) and [periodic snapshot fact table](periodic-snapshot-fact-table.md) designs gracefully but typically struggle with [accumulating snapshot fact table](accumulating-snapshot-fact-table.md)s, because in-place row updates conflict with cube load semantics.
- Cubes may impose constraints on dimension key structure for drill-down hierarchies; some products lack [role-playing dimension](role-playing-dimension.md) support or aliases, requiring separate physical dimensions instead.

### Cube as primary storage versus a supplementary layer

A cube can replace relational storage outright as the *primary* store for a subject area's dimensional data (common in smaller, tightly-scoped domains like packaged budgeting analytics), or it can *supplement* a star schema, built as a derived, secondary store loaded from the relational data. As primary storage, the cube's scalability limits are a real concern — especially when it is loaded straight from operational data with no separate atomic repository behind it, since any aggregation performed in the cube is analytic detail permanently lost. Used as a supplement instead, the star retains comprehensive, granular data while the cube adds fast interactive query capability on top, serving the same purpose as [aggregate fact table](aggregate-fact-table.md)s — this pairing, star for scale plus one or more cubes for speed, is described as the foundation of many successful implementations, and many multidimensional products are built specifically to generate cubes from an underlying star.

A cube built to summarize *another* cube, by contrast, usually delivers little benefit — a cube is already a high-performance structure with facts precomputed across its dimension members, so re-aggregating an already-aggregated cube rarely pays for itself. The exception is a product that lets an administrator dial down a cube's own degree of pre-summarization to improve storage scalability (cubes traditionally scale worse than stars, growing combinatorially with more dimensions) at a performance cost — in that configuration, pairing a storage-tuned base cube with a separate, more heavily pre-summarized aggregate cube can make sense, mirroring the same base/aggregate relationship a relational [aggregate fact table](aggregate-fact-table.md) has with its own base star.

## Multiple cubes are the norm

Unlike the relational world's hand-wringing over multiple semantic layers,
OLAP expects several cubes, and the patterns that need derived schemas or
views relationally become simply new cubes here. Cubes per process plus
dedicated merged cubes for each cross-process comparison (a merged
orders-and-shipments cube feels natural in OLAP, where it feels like a
kludge to a SQL generator); a safe limited cube for novices alongside a
flexible one for experts (e.g., unenforced semi-additivity, or a primary-
member-only cube next to a full multi-member impact-reporting cube — see
[bridge semantic layer configurations](bridge-semantic-layer-configurations.md));
factless scenarios resolved by cube choice itself, since selecting the cube
determines analysis scope with no join-path ambiguity. Auto-generated cubes
need the same scrutiny as auto-generated SQL: aggregates and scope-narrowing
slices mirror the source star's dimensional structure and generate
accurately, but merged, snapshot-from-transaction, accumulating-snapshot,
and coverage-juxtaposing cubes must follow the proper
[drilling-across](drilling-across.md) process or risk double-counting — some
generators handle this, others need manual construction (vendor cube
routines, or a merged fact table built first with the cube auto-generated
from it). Keep manual control of the refresh cycle even where automatic
generation exists, so the cube stays governable inside a dependency-laden
refresh architecture.

The counter-pressure is **cube proliferation**, OLAP's analog of
semantic-layer sprawl: cubes are less scalable and therefore more targeted,
so several cubes per process may be needed for performance — but never
one-cube-per-report. Each cube costs design, build, and maintenance
resources; design every cube for a *mix* of reporting needs and prefer
reusing existing cubes for each new report.

## Attribute hierarchies and competing hierarchies

Many OLAP products rely on declared **attribute hierarchies** in the source
star (`All Products → Categories → Brands → Products`) to set both the
summarization level a generated cube includes and the drill path inside it —
drilling into a category goes to brand next, per the declared hierarchy.
Where used, document the hierarchy as part of the dimensional design, noting
it is a narrow view of how a dimension can summarize (several valid
hierarchies usually coexist) and that some tools require an explicit unique
identifier per level.

Some hierarchy-based tools admit only one hierarchy per dimension — a day
dimension with both calendar-year and fiscal-year hierarchies, or a product
dimension segmented by production method vs. marketing category, cannot be
expressed once. The fix is aliasing the source star twice at the logical
level (views/aliases) with a different hierarchy on each alias, then
generating separate cubes per alias — including where hierarchies drive
drilling rather than just generation (separate marketing-hierarchy and
manufacturing-hierarchy orders cubes holding the same attributes, differing
only in drill behavior). The same aliasing covers useful
non-hierarchical summarization paths, e.g., summarizing directly by a
low-cardinality `color` attribute nested at product level
(`All Products → Product Color → Product`).

## Type 1 changes force cube rebuilds

Auto-generated cubes struggle with type 1 overwrites the same way aggregate
stars containing type 1 attributes do: restating facts needs before/after
detail values lost once the source star is overwritten in place, so most
tools discard and rebuild the entire cube on any type 1 change to a
contained attribute. Either bar type 1 attributes from cube-included
attributes (avoiding rebuilds at the cost of analytic flexibility, since
type 1 is often the business-correct semantics) or accept them and plan for
full rebuilds on every refresh that touches them.
