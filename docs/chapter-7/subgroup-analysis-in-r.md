---
summary: '<p>In meta, a subgroup analysis is not a new function — it is one argument. Every pooling function (metagen, metacont, metabin, …) accepts a subgroup argument, and the cl…</p><span class="toc-summary__sub">Key ideas</span><p class="toc-summary__chips">separate · Results for subgroups · Test for subgroup differences · not statistically significant · meta-regression</p>'
---
# Subgroup Analysis in R

> **Chapter 7 · Subgroup Analyses** · _AI-generated study companion to Harrer, Cuijpers, Furukawa & Ebert's *Doing Meta-Analysis with R* — not authoritative; trust the book._

<div class="ep-nav" markdown>

[← Limitations & Pitfalls of Subgroup Analyses](../chapter-7/limitations-of-subgroup-analyses.md){ .md-button }

[The Meta-Regression Model →](../chapter-8/the-meta-regression-model.md){ .md-button }

</div>

In `{meta}`, a subgroup analysis is not a new function — it is one argument. Every pooling function (`metagen`, `metacont`, `metabin`, …) accepts a `subgroup` argument, and the cleanest way to add one to an *existing* meta-analysis is to `update()` the object you already built. The whole fixed-effects (plural) model from the earlier lessons runs in a single line. What matters is reading the output correctly — because the same three numbers (subgroup effects, the between-groups $Q$-test, and the $\tau^2$ choice) are where a reviewer catches an over-claim.

We reuse `m.gen`, the random-effects `ThirdWave` meta-analysis (18 studies of third-wave psychotherapies, effect = Hedges' $g$). The data set carries a `RiskOfBias` column labelling each study **high** or **low**; the a-priori question is whether effects differ by risk of bias.

## In R

First, confirm the subgroup labels exist and are spelled identically — `{meta}` groups by exact string match, so a stray "High" vs "high" would silently create a third subgroup:

```r
# Inspect the subgroup column before trusting it
head(ThirdWave[, c("Author", "RiskOfBias")])
```
```text
##            Author RiskOfBias
## 1     Call et al.       high
## 2 Cavanagh et al.        low
## 3   DanitzOrsillo       high
## 4  de Vibe et al.        low
## 5  Frazier et al.        low
## 6  Frogeli et al.        low
```

Now run the subgroup analysis. Because `m.gen` is already a random-effects model, `update()` pools *within* each subgroup random-effects automatically — nothing to set. `tau.common = FALSE` asks for a **separate** $\tau^2$ per subgroup:

```r
update(m.gen,
       subgroup = RiskOfBias,   # column holding the subgroup label
       tau.common = FALSE)      # estimate tau^2 separately in each subgroup
```
```text
## Number of studies combined: k = 18
##
##                              SMD            95%-CI    t  p-value
## Random effects model (HK) 0.5771 [ 0.3782; 0.7760] 6.12 < 0.0001
##
## Results for subgroups (random effects model (HK)):
##                     k    SMD           95%-CI  tau^2    tau     Q   I^2
## RiskOfBias = high   7 0.8126 [0.2835; 1.3417] 0.2423 0.4922 25.89 76.8%
## RiskOfBias = low   11 0.4300 [0.2770; 0.5830] 0.0099 0.0997 13.42 25.5%
##
## Test for subgroup differences (random effects model (HK)):
##                   Q d.f. p-value
## Between groups 2.84    1  0.0917
```

Read it top-down. The **`Results for subgroups`** block is two mini meta-analyses side by side. High-risk studies ($k=7$) pool to $g = 0.81$ with $I^2 = 77\%$; low-risk studies ($k=11$) pool to $g = 0.43$ with $I^2 = 26\%$. The low-risk effect is *smaller* — the book notes this is the usual pattern, because **biased studies tend to overestimate treatment effects**. So the point estimates differ by a lot (0.81 vs 0.43), and both subgroups are individually significant (neither CI touches 0).

But "both significant and far apart" is **not** the test. The answer lives in **`Test for subgroup differences`**: $Q_{\text{between}} = 2.84$ on $G-1 = 1$ degree of freedom, $p = 0.09$. That is above 0.05 — the difference is **not statistically significant** (a "trend" at best). The honest conclusion is that we *cannot* claim risk of bias moderates the effect, despite the eye-catching 0.81-vs-0.43 gap. Reading the two subgroup CIs and declaring a difference would be exactly the cardinal error from the previous lesson.

## Common vs separate τ²

The earlier default gave each subgroup its own heterogeneity estimate. The alternative — a single $\tau^2$ shared across subgroups — is `tau.common = TRUE`:

```r
update(m.gen, subgroup = RiskOfBias, tau.common = TRUE)
```
```text
##                     k    SMD           95%-CI  tau^2    tau     Q   I^2
## RiskOfBias = high   7 0.7691 [0.2533; 1.2848] 0.0691 0.2630 25.89 76.8%
## RiskOfBias = low   11 0.4698 [0.3015; 0.6382] 0.0691 0.2630 13.42 25.5%
##
## Test for subgroup differences (random effects model (HK)):
##                    Q d.f. p-value
## Between groups  1.79    1  0.1814
## Within groups  39.31   16  0.0010
```

Two things change. First, both subgroups now report the *same* $\tau^2 = 0.069$ — that is what "common" means, and it slightly shifts the pooled effects (0.77 and 0.47). Second, you now get **two** $Q$-tests: `Between groups` ($Q = 1.79$, $p = 0.18$) is the actual subgroup test, and `Within groups` ($Q = 39.31$, $p = 0.001$) is just the ordinary "is there excess variability inside the subgroups?" heterogeneity check — it says yes, as usual. The subgroup difference is again non-significant ($p = 0.18$).

!!! note "Simplify"
    **Which $\tau^2$ should you use?** Separate ($\tau.common = FALSE$) is more honest when subgroups plausibly have different heterogeneity *and* each subgroup has enough studies to estimate it. Common ($\tau.common = TRUE$) is a stabiliser: when a subgroup is small ($k_g \le 5$) its own $\hat\tau^2$ is too noisy to trust, so borrowing one pooled value across subgroups is safer. Here every subgroup has $k \ge 7$ and there's no strong reason to force equal heterogeneity, so separate estimates are defensible — and, crucially, **the conclusion is the same either way** (no significant difference, $p = 0.09$ vs $p = 0.18$). When the two choices *disagree*, that fragility is itself worth reporting.

## Reporting and extraction

Subgroup results are reported as a table: the effect and heterogeneity per subgroup, each subgroup's own $p$-value, and — the load-bearing number — the $p$ for the *test of subgroup differences*. Note the distinction the book stresses: the per-subgroup $p$-values (both significant here) say each subgroup effect differs from zero; the $p_{\text{subgroup}}$ says whether the subgroups differ *from each other* (they don't). To pull the subgroup-specific $p$-values out programmatically, save the `update()` result to an object and read its `pval.random.w` element with `$`.

!!! tip "▶ Verifying a meta-analysis"
    - **Go straight to `Test for subgroup differences`.** That $Q_{\text{between}}$ $p$-value is the only thing that licenses a "differs by subgroup" claim. Here $p = 0.09$ → no claim, regardless of the 0.81-vs-0.43 gap.
    - **Reject "significant in high-risk, therefore different."** Per-subgroup significance (the `SMD`/CI columns) tests each effect against zero, *not* against the other subgroup. Do not let a review conflate the two.
    - **Check the per-subgroup $k$.** A subgroup with $k \le 5$ has an untrustworthy own-$\tau^2$; expect `tau.common = TRUE`, and be wary of any difference resting on a tiny subgroup.
    - **Ask whether the split changed the answer.** If separate vs common $\tau^2$ flip significance across 0.05, the finding is fragile — the review should disclose both.
    - **Confirm exact-match labels.** Inconsistent strings ("high"/"High") silently spawn phantom subgroups — a data-hygiene bug that quietly corrupts the whole test.

Next chapter: **meta-regression** — the general model of which this subgroup analysis is just the categorical special case, letting a *continuous* moderator into the picture.


<div class="ep-nav" markdown>

[← Limitations & Pitfalls of Subgroup Analyses](../chapter-7/limitations-of-subgroup-analyses.md){ .md-button }

[The Meta-Regression Model →](../chapter-8/the-meta-regression-model.md){ .md-button }

</div>
