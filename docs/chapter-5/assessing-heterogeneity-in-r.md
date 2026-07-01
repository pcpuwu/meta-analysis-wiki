---
summary: '<p>You now know each heterogeneity measure in isolation. In practice they all arrive together, printed in one summary() block, and the reviewer&#x27;s job is to read that bloc…</p><span class="toc-summary__sub">Key ideas</span><p class="toc-summary__chips">prediction interval · Knapp–Hartung (HK) · negative · excludes zero · moderate-to-substantial · outliers and influential cases</p>'
---
# Assessing Heterogeneity in R (incl. Prediction Intervals)

> **Chapter 5 · Between-Study Heterogeneity** · _AI-generated study companion to Harrer, Cuijpers, Furukawa & Ebert's *Doing Meta-Analysis with R* — not authoritative; trust the book._

<div class="ep-nav" markdown>

[← Heterogeneity Variance τ² and Which Measure to Use](../chapter-5/tau-squared.md){ .md-button }

[Outliers & Influential Cases →](../chapter-5/outliers-and-influence.md){ .md-button }

</div>

You now know each heterogeneity measure in isolation. In practice they all arrive together, printed in one `summary()` block, and the reviewer's job is to read that block fluently — to glance at a `{meta}` output and know within seconds whether the pooled effect is trustworthy. This lesson walks through the book's `m.gen` (the 18-study `ThirdWave` analysis) summary line by line, and shows the one argument you must add to get the single most important line of all: the **prediction interval**.

## Turning on the prediction interval

`{meta}` computes prediction intervals but does **not** print them by default. You add them by updating the existing object — no need to refit from scratch:

```r
m.gen <- update(m.gen, prediction = TRUE)   # re-print with the prediction interval
summary(m.gen)
```

`update()` re-runs the analysis carrying over every prior setting (REML estimator, Knapp–Hartung, etc.) and only flips `prediction` on. You could equally pass `prediction = TRUE` in the original `metagen()` call.

## Reading the summary

```text
## Number of studies combined: k = 18
##
##                              SMD            95%-CI    t  p-value
## Random effects model (HK) 0.5771 [ 0.3782; 0.7760] 6.12 < 0.0001
## Prediction interval              [-0.0572; 1.2115]
##
## Quantifying heterogeneity:
##  tau^2 = 0.0820 [0.0295; 0.3533]; tau = 0.2863 [0.1717; 0.5944];
##  I^2 = 62.6% [37.9%; 77.5%]; H = 1.64 [1.27; 2.11]
##
## Test of heterogeneity:
##      Q d.f. p-value
##  45.50   17  0.0002
##
## Details on meta-analytical method:
## - Restricted maximum-likelihood estimator for tau^2
## - Q-profile method for confidence interval of tau^2 and tau
## - Hartung-Knapp adjustment for random effects model (df = 17)
## - Prediction interval based on t-distribution (df = 16)
```

Read it top to bottom:

- **Pooled effect.** $g = 0.58$, 95% CI $[0.38, 0.78]$. The statistic is a **$t$** (6.12), not a $z$ — the tell-tale that **Knapp–Hartung (HK)** is on, and the `(HK)` label confirms it.
- **Prediction interval $[-0.06, 1.21]$.** This is the headline for a supplement audit: despite a "significant" positive average, a *future* study could plausibly find a **negative** effect. The interval crosses zero. It is also broad — very large effects are possible too. The confidence interval said "the average is solidly positive"; the prediction interval says "any single future context might not be." Both are true, and only the PI carries the study-to-study risk.
- **`Quantifying heterogeneity`.** $\tau^2 = 0.08$, CI $[0.03, 0.35]$ — the interval **excludes zero**, so real between-study heterogeneity is present. $\tau = 0.29$ is that spread in $g$-units (a standard deviation of the true effects). $I^2 = 62.6\%$ CI $[37.9\%, 77.5\%]$ — by the 25/50/75 rule, **moderate-to-substantial**; note the CI is wide even with 18 studies. $H = 1.64$ (scatter ~1.6× the chance expectation).
- **`Test of heterogeneity`.** $Q = 45.5$ against $K-1 = 17$ — far above the chance budget, so $p = 0.0002$. Significant, yes — but as the book repeats, don't lean on the $Q$-test alone.
- **`Details`.** These lines are an audit trail: which $\tau^2$ estimator (REML), which $\tau^2$ CI method (Q-profile), whether HK is applied, and that the PI uses a $t$-distribution. A reviewer should always read them — they reveal the modelling choices that the headline numbers depend on.

The book's own one-sentence report of this result: *"between-study heterogeneity variance $\hat\tau^2 = 0.08$ (95%CI 0.03–0.35), $I^2 = 63\%$ (95%CI 38–78%); prediction interval $g = -0.06$ to $1.21$, indicating negative intervention effects cannot be ruled out for future studies."* Notice it reports $\tau^2$, $I^2$-with-CI, *and* the PI — exactly the "don't rely on one measure" rule from the previous lesson.

## What a zero-spanning prediction interval means

This is the interpretive crux. A prediction interval that crosses zero does **not** mean the intervention doesn't work on average — the CI here is comfortably positive. It means the *true effect varies enough* that some future study, in some plausible context, could land at or below zero. For a supplement decision that is a materially different message from the point estimate: the average is beneficial, but you cannot promise benefit in every setting. The book tempers this with a caveat — broad prediction intervals are *common*, so a zero-crossing PI is a flag to investigate (are outliers or subgroups inflating $\tau^2$?), not an automatic verdict of "no effect."

That investigation is precisely where the chapter goes next: the moderate-to-substantial $I^2$ here (>50%) triggers the book's rule-of-thumb to hunt for outliers and influential cases.

!!! tip "▶ Verifying a meta-analysis"
    - **No prediction interval in the output → send it back.** If the report shows only a confidence interval, `prediction = TRUE` was never set. For a supplement claim, the PI is the line that tells you whether benefit generalizes.
    - **Prediction interval crosses zero but the conclusion is unconditional → challenge.** "Effective" must become "effective on average, but not guaranteed in every context." Ask whether outliers/subgroups drive the wide PI.
    - **$t$-statistic vs. $z$.** A $z$ in the pooled row means **no** Knapp–Hartung — with ~5–10 studies that inflates false positives; challenge a borderline-significant result computed without HK.
    - **$\tau^2$ CI includes zero but text claims heterogeneity (or excludes zero but text claims homogeneity) → mismatch.** The prose must agree with the interval.
    - **Skipped the `Details` block → incomplete audit.** Always confirm the $\tau^2$ estimator and CI method; a DerSimonian–Laird $\tau^2$ with few studies and high heterogeneity is biased and warrants a re-run.
    - **$I^2 > 50\%$ but no outlier/influence analysis follows → flag.** The book's own guideline is to investigate robustness past that threshold.

Next: **outliers and influential cases** — the tools (`find.outliers`, leave-one-out, the Baujat plot, `InfluenceAnalysis`) for finding *which* studies drive that heterogeneity.


<div class="ep-nav" markdown>

[← Heterogeneity Variance τ² and Which Measure to Use](../chapter-5/tau-squared.md){ .md-button }

[Outliers & Influential Cases →](../chapter-5/outliers-and-influence.md){ .md-button }

</div>
