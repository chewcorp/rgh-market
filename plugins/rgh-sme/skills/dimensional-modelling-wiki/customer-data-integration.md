---
type: concept
title: Customer Data Integration
description: Consolidating customer reference data from many touch-point systems into one dimension or into partially conformed multiple dimensions, with matching and deduplication as the hard part.
sources:
  - title: "The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling, 3rd Edition"
    resource: "The Data Warehouse Toolkit (Kimball, Ross), 3rd ed., ch. 8"
---

With many customer-facing processes, the design choice is between a single customer dimension distilled from all source-system versions of customer records, or multiple customer dimensions tied together by [conformed dimensions](conformed-dimensions.md) attributes — see [partial conformity across many similar dimensions](conformed-dimensions.md) for the incremental alternative when one fully comprehensive dimension is impossible.

## Single customer dimension (downstream MDM)

A "best of breed" single customer dimension distills data from several operational systems, but a unique customer often has multiple identifiers across touch-point systems, and source data entry systems often lack adequate validation. An operational CRM objective is a unique customer identifier that restricts creation of redundant identifiers, but true centralized master data management — a system taking sole responsibility for the enterprise-wide customer entity — is rare; more commonly the data warehouse itself extracts multiple incompatible customer files and builds a downstream MDM system in ETL.

There is no shortcut for this consolidation. Attributes should reflect the "best" available source enterprise-wide; a national change of address (NCOA) process should be integrated to capture address changes. The heavy lifting is customer matching and deduplication — removing duplicates and invalid addresses to cut costs from redundant, misdirected, or undeliverable communication, avoid misleading customer counts, and improve satisfaction via cleaner communication. Matching is genuinely sophisticated: fuzzy logic, address-parsing algorithms, and large lookup directories for address elements and postal codes that vary by country. Commercial matching products and services often standardize against census codes (state, country, census tract, block group, MSA, lat/long) to facilitate merging external data, and support **householding** — grouping or linking customers with similar name and address information. Some services maintain an enormous external reference file (for example, of everyone in the US) to match against rather than only doing intrafile matching. These tools are expensive and complex but can be worthwhile when customer matching is strategic. Effective consolidation balances accurate source-system capture with powerful ETL-side cleansing and merging tools.

## Partial conformity as the lighter path

When dozens of internal and external customer-facing data sources exist at wildly varying granularity and consistency, with no guaranteed high-quality shared key and no control over the sources, building one fully comprehensive conformed customer dimension across all of them is often impossible. The lighter-weight alternative — conforming only on shared attributes, planting them incrementally across customer-related dimensions without changing grain or breaking existing applications, then [drilling across](drilling-across.md) where those attributes exist — is documented under partial conformity in [conformed dimensions](conformed-dimensions.md). Geographic attributes (city, county, state, country) are typically an easier next target after an initial high-level attribute such as customer category.

## Related integration pitfalls

Do not combine metrics from separate [fact-table](fact-table.md)s by joining them directly through a shared customer dimension — that produces wrong answers whenever the two fact tables have different cardinalities relative to the dimension (a many-to-one-to-many join). The fix is [drilling across](drilling-across.md); for frequently combined process pairs, a [consolidated fact table](consolidated-fact-table.md) may be worth the ETL cost, with explicit business rules for differing cardinality.

Faster delivery of customer behavior data trades against data quality — see [real-time fact table](real-time-fact-table.md) for the latency-versus-quality trade-off and the practical hybrid of intraday delivery plus nightly batch correction.
