---
type: concept
title: Structural Equation Modeling
description: A two-stage statistical modeling technique that validates multi-item measurement models before testing predictive structural relationships between latent constructs.
sources:
  - title: "Accelerate: The Science of Lean Software and DevOps: Building and Scaling High Performing Technology Organizations"
    resource: "Accelerate (Nicole Forsgren, Jez Humble, Gene Kim), appendix C"
---
# Structural Equation Modeling

In complex socio-technical systems research, properties of interest (such as organizational culture, leadership, or system observability) are often [latent constructs](construct-validity-through-multi-item-measurement.md) that cannot be measured directly. **Structural Equation Modeling (SEM)**, and specifically **Partial Least Squares SEM (PLS-SEM)**, is a statistical method designed to validate how these constructs are measured and to test the predictive relationships between them.

Following established academic research design standards (Gefen & Straub 2005), a rigorous SEM analysis follows a two-stage empirical pipeline:

```
┌─────────────────────────────────────────┐
│ STEP 0: Bias & Non-Response Testing     │
│ (Chi-Square, T-Tests, Harman's CMB)     │
└────────────────────┬────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────┐
│ STAGE 1: Measurement Model Validation   │
│ (Factor Analysis, AVE, Reliability)     │
└────────────────────┬────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────┐
│ STAGE 2: Structural Model Testing       │
│ (PLS-SEM Path Coefficients, R²)         │
└─────────────────────────────────────────┘
```

## Step 0: Controlling for Bias
Before validating the measurement model, researchers must rule out systematic biases in the data collection:
- **Non-Response Bias**: Checked by comparing early responders to late responders (using T-tests) across measurement items. Significant differences indicate that the sample is not representative of the broader population.
- **Common Method Bias (CMB)**: Occurs when the measurement method itself introduces systematic variance (e.g., self-reporting all variables in a single survey). This is checked using:
  - **Harman's Single-Factor Test**: Ensures a single latent factor does not account for the majority of variance.
  - **Marker Variable Test**: Adjusts correlations against a theoretically unrelated marker variable to confirm true statistical significance.

## Stage 1: Measurement Model Validation
Before testing predictive paths, the candidate latent constructs must satisfy psychometric validation criteria (see [Construct Validity Through Multi-Item Measurement](construct-validity-through-multi-item-measurement.md)):
- **Factor Loadings**: Using Exploratory Factor Analysis (EFA) or Confirmatory Factor Analysis (CFA) with Varimax rotation. Items must load strongly ($>0.60$) on their primary factor and show minimal cross-loadings.
- **Average Variance Extracted (AVE)**: Measures convergent validity. An $\text{AVE} > 0.50$ indicates that the construct captures more than 50% of its items' variance. For discriminant validity, the square root of the AVE ($\sqrt{\text{AVE}}$) must exceed any correlation with other constructs.
- **Internal Consistency & Reliability**: Verified via **Cronbach's Alpha ($\alpha$)** and **Composite Reliability (CR)**. Both metrics must be $\ge 0.70$. CR is preferred for short Likert scales as it compensates for scale-length bias.

## Stage 2: Structural Hypothesis Testing
Once the constructs are validated, the structural model evaluates the proposed hypotheses:
- **PLS-SEM (Partial Least Squares)**: Frequently used in exploratory research. It optimizes the prediction of target dependent variables, handles non-normally distributed field data, and accommodates complex causal pathways without requiring massive sample sizes.
- **Path Coefficients ($\beta$)**: Measure the strength and direction of the relationships between constructs, showing how change in one latent construct predicts change in another.

## Verification Action
When reviewing socio-technical claims built on survey or self-reported data:
1. Check if the authors jumped straight to regression or structural modeling without first publishing their measurement model validation statistics (AVE, Factor Loadings, Composite Reliability). If they did, treat the predictive claims as unverified.
2. Look for explicit controls for non-response bias and Common Method Bias. A lack of CMB testing dramatically reduces confidence in claims where independent and dependent variables are collected from the same respondent at the same time.

## See Also
- [Construct Validity Through Multi-Item Measurement](construct-validity-through-multi-item-measurement.md)
- [Sampling and Measurement Bias](sampling-and-measurement-bias.md)
