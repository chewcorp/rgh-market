---
type: concept
title: Taxonomy of Data Analysis Methods
description: A seven-tier classification of analytical methods that defines the strength and limits of claims derived from data, ranging from exploratory pattern discovery to causal and mechanistic analysis.
sources:
  - title: "Accelerate: The Science of Lean Software and DevOps: Building and Scaling High Performing Technology Organizations"
    resource: "Accelerate (Nicole Forsgren, Jez Humble, Gene Kim), ch. 12"
---
# Taxonomy of Data Analysis Methods

To verify claims based on quantitative data, a reviewer must match the claim's strength to the type of analysis that generated it. The strength of data-driven assertions follows a seven-tier taxonomy, where each level increases in predictive and causal power but also requires stricter assumptions and data types.

```
                             ┌─────────────────────────────────────────┐
                             │ 1. Exploratory (Pattern discovery)      │
                             ├─────────────────────────────────────────┤
                             │ 2. Descriptive (Means, distributions)   │
                             ├─────────────────────────────────────────┤
                             │ 3. Pearson Correlation (Linear r)       │
TAXONOMY OF DATA ANALYSIS ──┼─────────────────────────────────────────┤
   METHODS                  │ 4. Inferential Predictive (Theory-Driven│
                            │    PLS-SEM & Linear Regression)         │
                            ├─────────────────────────────────────────┤
                            │ 5. Predictive Forecasting (Time-Series) │
                            ├─────────────────────────────────────────┤
                            │ 6. Causal (Randomized Experiments/A/B)  │
                            ├─────────────────────────────────────────┤
                            │ 7. Mechanistic (Exact Physical Laws)    │
                            └─────────────────────────────────────────┘
```

## The Seven Analysis Tiers
1. **Exploratory Analysis**: Focused on finding trends, patterns, or anomalies in data without prior hypothesis constraints. Useful for generating hypotheses, but cannot validate them.
2. **Descriptive Analysis**: Summarizes the characteristics of a sample (e.g., averages, medians, percentages). It describes *what* the sample looks like but does not generalize to the broader population.
3. **Pearson Correlation ($r$)**: Measures the strength and direction of linear co-movement between two variables ($r \in [-1, +1]$). It is vulnerable to [spurious correlation](spurious-correlation-detection.md) and does not establish direction or causation.
4. **Inferential Predictive Analysis**: Theory-driven hypothesis testing in real-world, complex settings (e.g., using [Structural Equation Modeling](structural-equation-modeling.md) or multiple linear regression). It tests whether specific capability levers predict outcomes, accounting for measurement error and multiple variables.
5. **Predictive Analysis**: Forecasting future values based on historical time-series datasets.
6. **Causal Analysis**: The gold standard for establishing cause-and-effect. It requires randomized controlled experiments (e.g., online A/B testing) to break the influence of confounding variables.
7. **Mechanistic Analysis**: Deterministic modeling based on exact physical or mathematical laws (e.g., thermodynamics in engineering). Unsuited for complex, adaptive socio-technical systems.

## Verification Action
When reviewing a document that uses data to support a claim:
- Identify which analysis tier was actually used.
- Watch for **claim escalation**: upgrading a claim from a lower tier to a higher tier without the corresponding analytical support (e.g., reporting a correlation as causal, or generalizing a descriptive statistic of a sample to a broader population without inferential modeling).
- Ensure that socio-technical claims (which cannot use mechanistic analysis due to human factors) are backed by either randomized causal experiments (A/B testing) or robust inferential predictive modeling (PLS-SEM), rather than mere descriptive stats or simple correlation.

## See Also
- [Correlation vs. Causation](correlation-vs-causation.md)
- [Causal Language Calibration](causal-language-calibration.md)
- [Structural Equation Modeling](structural-equation-modeling.md)
- [Experimental vs. Observational Causal Evidence](experimental-vs-observational-causal-evidence.md)
- [Hierarchical Cluster Analysis](hierarchical-cluster-analysis.md)
