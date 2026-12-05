---
type: concept
title: Minimum API Description
description: >
  Every published API must document endpoint addresses, operations, message
  shapes, field meanings, and error forms.
sources:
  - title: "Patterns for API Design"
    resource: "Zimmermann et al., ch. 9"
---

Examples alone force clients to infer optionality, constraints, and missing
cases. The minimum technical contract identifies each operation and specifies
request and response structures, element semantics, authentication placement,
and structured errors in a language-independent form.

HTTP verbs provide only part of operation meaning; domain effects and data
contracts still require explicit description.
