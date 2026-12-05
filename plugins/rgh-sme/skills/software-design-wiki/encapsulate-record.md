---
type: concept
title: Encapsulate Record
description: >
  Wrapping a mutable record in a class hides which values are stored versus
  derived and smooths future renames, in exchange for the extra step of
  building a class — a cost that mostly evaporates for genuinely immutable
  values.
sources:
  - title: "Refactoring: Improving the Design of Existing Code (2nd ed.)"
    resource: "Refactoring (Fowler, with Kent Beck), ch. 7 (formerly Replace Record with Data Class)"
---

The chapter this belongs to is framed by Parnas's principle that the most
important criterion for decomposing modules is identifying secrets each
module should hide from the rest of the system — data structures are the
most common secret worth hiding this way.

For **mutable** data, an object hides which values are stored versus
derived, so callers don't need to know or care — and this encapsulation
smooths future renames, since both old and new field names can be exposed as
methods while callers migrate gradually (see [Rename
Variable](rename-variable.md)). For genuinely **immutable** values, this
concern mostly evaporates: you can store all relevant values directly in the
record, and renaming is as simple as copying the field. A generic
hashmap-style record with arbitrary keys is syntactically convenient but
pays for it with implicit structure — no way to tell whether a structure
uses `start`/`end` or `start`/`length` without reading usage sites. That
implicitness is fine at small, local scope but becomes a real cost as usage
widens, at which point a proper class beats merely making an implicit record
explicit. **Nested data** — a parsed JSON document, lists-of-hashmaps, or
any on-the-wire format that might change later — pays off especially when
unpredictable in-place updates are hard to track across call sites.

**Shallow record migration**: wrap a widely used `{name, country}`-style
record step by step — [Encapsulate Variable](encapsulate-variable.md)
produces a deliberately ugly, greppable raw-data getter (named for a short,
easily-found lifespan); storage becomes a thin class with both a raw accessor
and a proper object-returning accessor; every **writer** migrates to real
setters and every **reader** to real getters; delete the temporary
functions once migration completes. Optional polish: fold a generic inner
data blob into named instance fields rather than keeping a nested raw-data
holder — this severs any lingering external reference to the original input
record, which matters if that reference could otherwise leak out and silently
break encapsulation. If you choose *not* to fold, copy on assignment rather
than aliasing the inner blob.

**Mechanics**: apply [Encapsulate Variable](encapsulate-variable.md) to the
record-holding variable, using a deliberately ugly, greppable temporary
name for the wrapping accessors. Replace the record's storage with a thin
class wrapping it, exposing an accessor for the raw record, and route the
temporary functions through that accessor; test. Add new functions that
return the *object* rather than the raw record. Migrate every caller from
the raw-record accessor to the object-returning one, reading fields via
accessors on the object; test after each swap. For a nested record, tackle
callers that **update** the data first — the higher-risk direction — before
tackling reads, and consider handing readers a copy or a read-only proxy
rather than the live structure. A raw in-place mutation on a deep structure
is often pulled out via [Extract Function](extract-function.md) into a named
setter, then relocated onto the new class via [Move Function](move-function.md).
Once all callers are migrated, delete the raw-data accessor and the temporary
functions. If a field is itself a nested structure, recurse: apply Encapsulate
Record or [Encapsulate Collection](encapsulate-collection.md) to it too.

**Read strategies for deeply nested records** — several options, not one
prescribed answer:

1. Extract and move each read into its own method on the data class,
   mirroring the setter treatment — the class ends up with an explicit,
   complete API documenting every way the data is actually used, at the
   cost of potentially many narrow special-case methods for a rich structure.
2. Hand callers a full read-only-by-convention **copy** of the underlying
   structure via the same deep-copy raw-data getter used for the verification
   trick below — simple, and modern languages make navigating a returned
   structure convenient, but carries a real performance cost for large
   structures (measure before worrying) and a risk of confusing callers who
   assume mutating the copy affects the original; mitigate with a read-only
   proxy or recursively freezing the copy.
3. Apply Encapsulate Record **recursively** — turn nested records into their
   own classes, apply [Encapsulate Collection](encapsulate-collection.md) to
   nested collections, and build dedicated value objects, potentially combined
   with [Change Reference to Value](change-reference-value.md) to lock down
   updates fully. Most work and most control — worth it mainly when the
   structure is accessed heavily; not worth it if only a small part of a large
   structure is ever touched. A middle-ground — a getter that reaches deep into
   the structure but returns a wrapping object rather than raw unencapsulated
   data — is often the pragmatic compromise.

A practical verification trick for confirming every mutation site has been
caught: temporarily make the raw-data accessor return a deep copy instead of
the live object — with solid test coverage, any missed direct-mutation call
site will now silently fail to take effect and a test should catch it.
