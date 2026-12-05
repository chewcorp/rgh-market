---
type: concept
title: Cursor Pagination
description: >
  Split a large repetitive result set into bounded responses linked by opaque
  continuation tokens.
sources:
  - title: "Patterns for API Design"
    resource: "Zimmermann et al., ch. 3"
  - title: "API Design Patterns"
    resource: "JJ Geewax, ch. 21"
---

Pagination protects clients and providers from oversized transfer, parsing,
memory, and processing costs. A response returns one page and an opaque token
for the next; the request supplies that token and an advisory page size.

Cursors avoid exposing internal offsets and can provide more stable traversal
under concurrent collection changes, but they add state and coordination to the
contract. Combine them with [server-side filtering](server-side-list-filtering.md)
so clients page only through relevant resources.

Expose `pageToken`, `maxPageSize`, and `nextPageToken`. Completion is indicated
only by an empty next token; a short or empty result page can still have a
continuation. Prefer a last-seen cursor over a numeric offset, and encode a
point-in-time snapshot when the data store can support stable traversal.
