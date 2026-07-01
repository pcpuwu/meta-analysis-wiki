---
summary: '<p>With the model in hand, running one is almost anticlimactic: the meta package&#x27;s metareg function takes an existing meta-analysis object plus the name of a covariate, a…</p><span class="toc-summary__sub">Key ideas</span><p class="toc-summary__chips">Residual heterogeneity · Test of Moderators · The coefficient table · Knapp–Hartung adjustment · ecological bias</p>'
---
# Meta-Regression in R

> **Chapter 8 · Meta-Regression** · _AI-generated study companion to Harrer, Cuijpers, Furukawa & Ebert's *Doing Meta-Analysis with R* — not authoritative; trust the book._

<div class="ep-nav" markdown>

[← The Meta-Regression Model](../chapter-8/the-meta-regression-model.md){ .md-button }

[Multiple Meta-Regression, Interactions & Pitfalls →](../chapter-8/multiple-meta-regression.md){ .md-button }

</div>

With the model in hand, running one is almost anticlimactic: the `{meta}` package's `metareg` function takes an existing meta-analysis object plus the name of a covariate, and hands back the fitted mixed-effects model. The book reuses `m.gen` — the random-effects pool of the `ThirdWave` data (18 studies of "third-wave" psychotherapies on student stress) — and asks a continuous question: **do effect sizes drift with a study's publication year?** Everything a reviewer needs to judge the answer sits in one printout, so the skill here is reading, not typing.

## In R

The `ThirdWave` set ships without a year column, so the book builds one — the publication years, in the study order of the data frame — then feeds it to `metareg`:

```r
# One publication year per study, in ThirdWave's row order
year <- c(2014, 1998, 2010, 1999, 2005, 2014,
          2019, 2010, 1982, 2020, 1978, 2001,
          2018, 2002, 2009, 2011, 2011, 2013)

# metareg(<meta object>, <predictor>): fit the mixed-effects model.
# ~year is a formula: "model the effect size as a function of year".
m.gen.reg <- metareg(m.gen, ~year)
m.gen.reg
```
```text
## Mixed-Effects Model (k = 18; tau^2 estimator: REML)
##
## tau^2 (estimated amount of residual heterogeneity):     0.019 (SE = 0.023)
## tau (square root of estimated tau^2 value):             0.1371
## I^2 (residual heterogeneity / unaccounted variability): 29.26%
## H^2 (unaccounted variability / sampling variability):   1.41
## R^2 (amount of heterogeneity accounted for):            77.08%
##
## Test for Residual Heterogeneity:
## QE(df = 16) = 27.8273, p-val = 0.0332
##
## Test of Moderators (coefficient 2):
## F(df1 = 1, df2 = 16) = 9.3755, p-val = 0.0075
##
## Model Results:
##
##         estimate     se   tval   pval    ci.lb    ci.ub
## intrcpt   -36.15  11.98  -3.01  0.008  -61.551  -10.758  **
## year        0.01   0.00   3.06  0.007    0.005    0.031  **
```

## Reading the output

Work top to bottom — every block answers a different question.

**Residual heterogeneity.** `tau^2 = 0.019` is $\hat\tau^2_{\text{unexplained}}$: the between-study variance *left over* after year is accounted for. The `I^2` of 29.26% is its standardised twin — the share of leftover variability that is still genuine heterogeneity (not sampling noise). Compare against the plain random-effects fit, where `ThirdWave` had $I^2 = 63\%$: adding year roughly halved it.

**$R^2_*$.** The line `R^2 (amount of heterogeneity accounted for): 77.08%` is the headline. Year explains **77%** of the true-effect heterogeneity — recall $R^2_* = 1 - \hat\tau^2_{\text{unexplained}} / \hat\tau^2_{\text{total}}$, so a big number means the residual $\tau^2$ collapsed relative to the original. Substantial. (For a dataset this size, also *suspiciously* substantial — hold that thought.)

**Test of Moderators.** This is the omnibus "does the predictor matter at all?" test, here $p = 0.0075$ — year is a significant moderator. The `Test for Residual Heterogeneity` above it ($p = 0.033$) is the familiar $Q$-test asking whether *unexplained* heterogeneity remains; the book warns the $Q$-test is weak, so don't lean on it.

**The coefficient table** is where interpretation lives:

- `intrcpt = -36.15` is $\theta$: the predicted Hedges' $g$ when `year = 0` — i.e. a trial run in year 0 AD. Nonsensical as a real quantity, and a clean reminder that an intercept is a mathematical anchor, not a claim about reality. (Centering year on, say, 2000 would make it interpretable without changing the slope.)
- `year = 0.01` is $\beta$, the slope: **each additional calendar year raises the predicted $g$ by about 0.01**. Over the 1978–2020 span that is a real drift — newer third-wave trials report larger effects.
- The 95% CI for the slope is $[0.005,\ 0.031]$ and excludes 0, so the slope is significant. Crucially the test statistic is `tval`, not a $z$ — that $t$ is the fingerprint of the **Knapp–Hartung adjustment**, which `metareg` carried over automatically because `m.gen` used it. Without it you'd see Wald-type $z$ values and narrower, more false-positive-prone intervals.

## The bubble plot

```r
# bubble(): plot each study as a dot on the regression line.
# Dot size = study weight (bigger = more precise = more pull).
bubble(m.gen.reg, studlab = TRUE)
```

![Bubble plot: each ThirdWave study as a dot sized by its weight, scattered around the upward regression line of effect size against publication year.](bubble-1.png){ .slide }
_Bubble plot of the year meta-regression — *Doing Meta-Analysis with R* (Harrer et al.)._
{ .slide-cap }

Read it like any scatter-with-fit: the x-axis is the covariate (year), the y-axis the effect size, the line is $\theta + \beta\,\text{year}$, and each **bubble is one study, sized by its weight** — big bubbles are precise studies that anchor the line, small ones are pilots that should not. An upward tilt matches the positive slope. A reviewer scans for a single large bubble sitting far off the line (an influential outlier steering the slope) or a line propped up by one extreme year.

## A categorical predictor, for comparison

Feeding `metareg` the 0/1 `RiskOfBias` variable instead reproduces the previous chapter's subgroup analysis: $R^2_* = 15.66\%$ and a non-significant moderator ($p = 0.13$). The intercept ($g = 0.76$) is the high-risk subgroup's effect and the `RiskOfBiaslow` coefficient ($-0.29$) is the shift to low-risk, so the low-risk effect is $0.76 - 0.29 \approx 0.47$ — identical to a subgroup analysis assuming a **common $\tau^2$**. Same engine, dummy-coded.

!!! tip "▶ Verifying a meta-analysis"
    - **Slope vs intercept.** The scientific claim lives in the *slope* row (`year`, `dose`), never the intercept. If a review trumpets the intercept, or reads a weird intercept as a finding, flag it — it's just the value at covariate = 0.
    - **$z$ or $t$?** A `tval` column means Knapp–Hartung is on (good). A `zval` from ~18 or fewer studies means normal-based CIs that under-cover — challenge any "significant" moderator resting on them.
    - **Association, not causation.** "Effects rose with year" does not mean *year* caused it — later trials may differ in dose, population, or design. A slope is a red flag to investigate confounders, not a mechanism.
    - **$R^2_* = 77\%$ from 18 studies:** verify it survives an influence check. Pull the biggest bubble; if the slope and $R^2_*$ crater, the finding is one study, not a trend.
    - **Ecological reasoning.** The covariate is a *study-level* average (mean dose, % female). Concluding something about individual patients from it risks **ecological bias** — say the relationship holds across studies, not within.

Next: stacking several predictors at once — interactions, the overfitting trap, and the permutation test that keeps you honest.


<div class="ep-nav" markdown>

[← The Meta-Regression Model](../chapter-8/the-meta-regression-model.md){ .md-button }

[Multiple Meta-Regression, Interactions & Pitfalls →](../chapter-8/multiple-meta-regression.md){ .md-button }

</div>
