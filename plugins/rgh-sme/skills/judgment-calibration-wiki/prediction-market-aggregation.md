---
type: concept
title: Prediction Market Aggregation
description: >
  Trading shares in a claim aggregates dispersed judgment into a price that tracks true probability — well-calibrated with real or prize money, consistently overpriced with pure play money.
sources:
  - title: "How to Measure Anything: Finding the Value of Intangibles in Business"
    resource: "How to Measure Anything (Douglas W. Hubbard), ch. 13"
---

Participants buy and sell shares in a claim (e.g. "Person X will be the
nominee") paying a fixed amount if true; the share price directly reflects the
market's implied probability. Irrational bidders tend to lose money and exit,
while uncorrelated errors cancel in aggregate — though herd instinct can
sometimes amplify rather than cancel irrationality.

Empirical calibration checks compare claim prices against outcome frequencies
(the same logic as checking experts' "80% confident" hit rates): real-money
markets (TradeSports, 208 NFL games) are very well calibrated; play-money-with-
prizes (NewsFutures) fits nearly as well; pure play money with only bragging
rights (Foresight Exchange) systematically **overprices** — its public-submitted
claims are mostly bizarre long-shots (only ~23% ever come true) — but
consistently enough that a simple correction factor restores accuracy. Hubbard
reads this as empirical validation of de Finetti's probability-as-price
definition: as price rises, so does true event probability.

Business use: GE and Dow Chemical piloted markets on whether internal
innovations would prove marketable. Frame claims directly on the decision
threshold ("Product X exceeds $25M first-year revenue") rather than estimating
exact values. Caveats: unrelated claims lack real equities' interconnected
pricing dynamics, so bubble/panic analogies transfer poorly; markets need at
least two active participants per claim and suit slow-evolving tracked forecasts
better than many fast answers; and they are one aggregation tool among several,
not a universal solution. See [forecast aggregation hierarchy](forecast-aggregation-hierarchy.md)
and [judgment method selection](judgment-method-selection.md).
