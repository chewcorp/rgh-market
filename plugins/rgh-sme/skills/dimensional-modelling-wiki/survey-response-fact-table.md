---
type: concept
title: Survey Response Fact Table
description: A one-row-per-question-per-respondent fact table with dual role-playing employee dimensions plus survey, question, and response dimensions for slicing ratings.
sources:
  - title: "The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling, 3rd Edition"
    resource: "The Data Warehouse Toolkit (Kimball, Ross), 3rd ed., ch. 9"
---

Survey data (peer and management reviews, customer satisfaction, product
usage feedback) models as a [fact-table](fact-table.md) with one row per
question per respondent's survey — supporting average ratings per reviewed
employee, per department, and topic searches across a broad questionnaire
database:

- Two [role-playing dimension](role-playing-dimension.md) references to the
  employee dimension: the responding employee and the reviewed employee.
- A **survey dimension** describing the survey instrument, a **question
  dimension** carrying question text and categorization (the same question
  may appear on multiple surveys), and a **response dimension** with the
  response value and optional response categories (e.g., favorable/hostile).

Freeform survey remarks follow
[text comments dimension](text-comments-dimension.md) placement, not the
response dimension. For recursive employee reporting chains beyond a single
manager attribute, see [ragged hierarchy bridge table](ragged-hierarchy-bridge-table.md)
(and the durable-key discipline in
[outrigger dimension](outrigger-dimension.md) for bounding bridge growth
under type 2 churn); for open-ended skill-keyword attributes on the employee
dimension, see the bridge-vs-delimited-string trade-off in
[multivalued attribute query patterns](multivalued-attribute-query-patterns.md).
