---
type: concept
title: Voyage Grain Ladder
description: The nested leg, segment, trip, and itinerary grains for modeling journeys, and why a voyage schema starts at the lowest grain carrying meaningful metrics.
sources:
  - title: "The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling, 3rd Edition"
    resource: "The Data Warehouse Toolkit (Kimball, Ross), 3rd ed., ch. 12"
---

A voyage — a person or thing traveling from one point to another, possibly
with intermediate stops — appears in airlines, cargo shipping, and even
telecommunications route analysis (a phone network is "a map of possible
voyages that a call makes between origin and destination phone numbers").
Voyages decompose into a nested ladder of candidate [grains](grain.md),
each with different associated metrics:

- **Leg**: one takeoff-to-landing movement with no intermediate stops.
  Operations and capacity planning live here: load factors (seats), flight
  duration, minutes late at departure/arrival, on-time-arrival indicators.
- **Segment**: one flight number flown by one aircraft; may comprise several
  legs (SFO→MSP via DEN with no aircraft or flight-number change is one
  segment, two legs). The segment is the line item on a ticket coupon —
  passenger revenue and mileage credit are determined here, so marketing and
  revenue groups focus on this grain even though operations focuses on legs.
- **Trip**: what the customer actually experiences as a journey. If the flyer
  changes aircraft in Denver, the SFO→MSP trip spans two segments; the Denver
  stop is "merely a necessary evil," not the customer's intent.
- **Itinerary**: the entire ticket or reservation confirmation number.

Start at the **lowest grain carrying meaningful revenue metrics** — the
segment level in the airline case. Leg-level metrics can later be derived by
allocating segment metrics down (e.g., by leg mileage), and the conformed
dimensions built in the segment iteration are reused when leg-level data is
tackled.

The segment [fact table](fact-table.md) carries extensive
[role-playing dimension](role-playing-dimension.md) references (multiple
date, time, and airport roles over single physical tables), a large
passenger dimension, a profile mini-dimension for fast-changing flyer
attributes, aircraft, class of service flown, fare basis, and sales channel
dimensions, plus degenerate operational fields (itinerary, ticket, and flight
numbers, segment sequence number) and segment-grain facts (base fare,
facility charges, taxes, ancillary fees, miles flown and awarded).

## Linking segments into trips without changing grain

Segment grain alone cannot answer "where are they going?" — sequencing
segments by number does not reveal true trip endpoints, and inferring
stopovers from stop length at query time pushes complex logic into the BI
layer. Instead, add **trip origin** and **trip destination** as two more
airport [role-playing dimension](role-playing-dimension.md) references while
keeping the grain at segment level, resolving the stopover-vs-connection
boundary once at extraction time (e.g., any ticket stop longer than four
hours counts as a stopover). Some dimensions (fare basis, class of service
flown) do not cleanly aggregate to trip level, though they can still
constrain trip-level queries.

Build a trip-grain [aggregate fact table](aggregate-fact-table.md) only if
users constantly query at trip level and segment-level rollup shows genuine
performance or usability problems — a typical trip of three segments yields
barely a 3x speedup, "meaning it may not be worth the bother." Trip-grain
facts include aggregated metrics plus trip-only facts (e.g., number of
segments); class/fare dimensions do not apply. Related tables at their own
grains — a leg-grained activity table (durations, delays, fuel weights),
reservations, issued tickets, and a revenue-and-availability snapshot — share
the same conformed dimensions rather than stretching one table across
grains. See [city-pair route dimension](city-pair-route-dimension.md) for
the route attributes that make trip-level analysis legible.
