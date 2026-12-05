---
type: concept
title: Small-Sample Inference Rules
description: >
  Even tiny random samples sharply cut uncertainty from near-total ignorance — the median of a population lies between the min and max of five samples 93.75% of the time.
sources:
  - title: "How to Measure Anything: Finding the Value of Intangibles in Business"
    resource: "How to Measure Anything (Douglas W. Hubbard), ch. 3"
---

When starting from near-total ignorance, the first few observations give the
highest uncertainty-reduction payoff per unit of effort — high uncertainty does
not require proportionally more data to address.

**Rule of Five**: there is a 93.75% chance the population median lies between
the smallest and largest values in any random sample of five. Any one draw lands
above the median with 50% probability (a coin flip); all five above (or all
below) is 2 × 1/32 = 6.25%. Works for arbitrarily large populations — "five is
too small a fraction" is the misconception. Caveat: this bounds only the
*median*, and known biases (seasonality, non-response) are not corrected by the
rule itself.

**Single Sample Majority Rule**: under maximum uncertainty about a population
proportion (uniformly 0%–100%), one random sample matches the majority color
75% of the time — seeing one marble raises a blind majority-bet from 50% to 75%
odds.

Intuitions about sampling err in both directions: Kahneman and Tversky (1972)
found subjects wildly overestimated extreme-outcome probabilities in small
samples, while trained psychologists overestimated small-replication
confirmations ("belief in the [law of small numbers](law-of-small-numbers.md)").
Do the arithmetic instead of consulting the gut.
