---
type: concept
title: API Description Consistency
description: >
  Treat documentation changes as contract changes and keep schema, semantics,
  examples, versions, and policies synchronized.
sources:
  - title: "Patterns for API Design"
    resource: "Zimmermann et al., ch. 9"
---

Elaborate descriptions improve interoperability only when their repeated facts
do not contradict one another. Update field tables, examples, error catalogs,
version identifiers, and behavioral guidance in the same review as the API
change.

Automate schema and example validation, assign an owner, and remove obsolete
material rather than letting clients choose among inconsistent sources.
