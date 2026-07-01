---
summary: '<p>Once you accept that a study can contribute several correlated effect sizes, the practical question is: how do you pool them without pretending they are independent? I…</p><span class="toc-summary__sub">Key ideas</span><p class="toc-summary__chips">repeat · variance · nesting · 0.179 · level-3, between-cluster · 0.119</p><span class="toc-summary__sub">Key formula</span><div class="toc-summary__math"><span class="arithmatex">\(\texttt{random = }\sim\texttt{ 1 | cluster / effects\_within\_cluster}\)</span></div>'
---
# Fitting Three-Level Models in R

> **Chapter 10 · "Multilevel" Meta-Analysis** · _AI-generated study companion to Harrer, Cuijpers, Furukawa & Ebert's *Doing Meta-Analysis with R* — not authoritative; trust the book._

<div class="ep-nav" markdown>

[← The Multilevel Nature of Meta-Analysis](../chapter-10/the-multilevel-nature.md){ .md-button }

[Subgroup Analyses in Three-Level Models →](../chapter-10/subgroups-in-three-level-models.md){ .md-button }

</div>

Once you accept that a study can contribute several correlated effect sizes, the practical question is: how do you pool them *without* pretending they are independent? In R the answer is one function — `metafor::rma.mv` — plus one argument you must get exactly right: `random`. This lesson walks the book's `Chernobyl` example through fitting the model, reading the **two** heterogeneity variances, seeing how variation distributes across levels, and testing whether the third level earns its keep — the section that tells an auditor whether a "three-level meta-analysis" was specified correctly or just named.

## The data: dependence you can see

The `Chernobyl` data set (from `{dmetar}`) examines the correlation between ionizing radiation and human mutation rates:

```text
##                       author  cor   n    z se.z var.z radiation es.id
## 1 Aghajanyan & Suskov (2009) 0.20  91 0.20 0.10  0.01       low  id_1
## 2 Aghajanyan & Suskov (2009) 0.26  91 0.27 0.10  0.01       low  id_2
## 3 Aghajanyan & Suskov (2009) 0.20  92 0.20 0.10  0.01       low  id_3
## 4 Aghajanyan & Suskov (2009) 0.26  92 0.27 0.10  0.01       low  id_4
## 5     Alexanin et al. (2010) 0.93 559 1.67 0.04  0.00       low  id_5
## 6     Alexanin et al. (2010) 0.44 559 0.47 0.04  0.00       low  id_6
```

The tell is `author`: names **repeat**. Most studies contributed several effect sizes (different mutation-measurement methods, different index persons like exposed parents vs offspring). The `z`, `se.z`, `var.z` columns are the Fisher-$z$ transformed correlations plus their standard error and variance (Fisher-$z$ pools better than raw $r$); `es.id` is a unique per-effect ID. Effects are plainly nested — several inside one study — so a three-level model is the honest choice.

## The formula that carries the model

```r
library(metafor)

full.model <- rma.mv(yi = z,                        # effect sizes: Fisher-z correlations
                     V = var.z,                     # their VARIANCE (= squared SE)
                     slab = author,                 # study labels
                     data = Chernobyl,
                     random = ~ 1 | author/es.id,   # <- the nested random-effects structure
                     test = "t",                    # t-test on coefficients (like Knapp-Hartung)
                     method = "REML")               # restricted max-likelihood (recommended)
```

Most arguments are cousins of `{meta}`: `yi` is the effect column, `V` is its **variance** (not the SE — since $SE_k^2 = v_k$ you pass the squared standard error), `slab` is the study label. Two carry the modelling choices: `test = "t"` uses a $t$-distribution for coefficient tests (analogous to Knapp–Hartung, recommended over the default `"z"`), and `method = "REML"` estimates the variances by restricted maximum likelihood. Because `rma.mv` uses likelihood methods, the closed-form estimators of Chapter 4 (Paule–Mandel, DerSimonian–Laird) do **not** apply — only `"REML"` or `"ML"`.

The load-bearing argument is `random` — the one to scrutinise in someone else's code. Its grammar for a three-level model is fixed:

$$\texttt{random = }\sim\texttt{ 1 | cluster / effects\_within\_cluster}$$

Every three-level formula starts `~ 1 |` (the `~ 1` means "a random intercept" — a separate effect per group). The slash `/` declares **nesting**: **left of the slash is the level-3 cluster; right is the level-2 unit nested inside it.** Here effect sizes (`es.id`, level 2) nest within studies (`author`, level 3), so it reads `~ 1 | author/es.id`. Reverse the order and you model a different structure entirely — the single most common way to misspecify these models.

## Reading the two τ² estimates

```text
## Multivariate Meta-Analysis Model (k = 33; method: REML)
## Variance Components:
##             estim    sqrt  nlvls  fixed        factor
## sigma^2.1  0.1788  0.4229     14     no        author
## sigma^2.2  0.1194  0.3455     33     no  author/es.id
##
## Test for Heterogeneity:
## Q(df = 32) = 4195.8268, p-val < .0001
##
## Model Results:
## estimate      se    tval    pval   ci.lb   ci.ub
##   0.5231  0.1341  3.9008  0.0005  0.2500  0.7963  ***
```

Read the `Variance Components` first — `rma.mv` labels them by fitting order, the opposite of the intuitive naming, so read carefully:

- `sigma^2.1` = **0.179** is the **level-3, between-cluster** variance ($\tau^2_{\text{Level 3}}$). Clusters are studies here, so this is ordinary between-study heterogeneity. `nlvls = 14` → $K = 14$ studies.
- `sigma^2.2` = **0.119** is the **level-2, within-cluster** variance ($\tau^2_{\text{Level 2}}$) — variation *among effect sizes inside the same study*. `nlvls = 33` → those 14 studies carry 33 effect sizes.

`Model Results` gives the pooled effect: $z = 0.52$, 95% CI $[0.25, 0.80]$. Fisher-$z$ is not reader-friendly, so transform back with `convert_z2r` from `{esc}`:

```r
library(esc)
convert_z2r(0.52)
## [1] 0.4777
```

So $r \approx 0.48$ — a large association. The `Test for Heterogeneity` ($Q$, $p < .001$) merely confirms *some* true-effect variation exists; it does not say how it splits across levels — the more useful question.

## How the variance distributes across levels

A multilevel $I^2$ (Cheung 2014) answers that. Ordinary $I^2$ is the share of variation not due to sampling error; here that share splits in two — within-cluster and between-cluster. The `var.comp` function in `{dmetar}` computes it from the fitted model:

```r
i2 <- var.comp(full.model)
summary(i2)
## Level 1  1.25         ---     # sampling error
## Level 2 39.53       39.53     # within-cluster (within-study) heterogeneity
## Level 3 59.22       59.22     # between-cluster (between-study) heterogeneity
## Total I2: 98.75%
```

Only ~1% is sampling error; ~40% sits **within** studies (differences among a study's own effect sizes) and ~59% **between** studies. That within-study 40% is exactly the variance a flat two-level model would have hidden. `plot(i2)` visualises the split:

![Bar chart decomposing total variance into level-1 sampling error, level-2 within-cluster, and level-3 between-cluster heterogeneity.](unnamed-chunk-279-1.png){ .slide }
_Distribution of total variance across the three levels — §10.2.2, *Doing Meta-Analysis with R* (Harrer et al.)._
{ .slide-cap }

## Does the third level earn its place? Compare with `anova()`

A three-level model is only worth its extra parameter if it fits better than the two-level version. Refit with the level-3 variance pinned to zero (which collapses to a plain random-effects model assuming independence) via `sigma2 = c(0, NA)` — the vector is `c(level 3, level 2)`, `0` fixes a component, `NA` estimates it:

```r
l3.removed <- rma.mv(yi = z, V = var.z, slab = author, data = Chernobyl,
                     random = ~ 1 | author/es.id,
                     test = "t", method = "REML",
                     sigma2 = c(0, NA))          # force level-3 variance to 0

anova(full.model, l3.removed)
##         df   AIC   BIC  AICc logLik   LRT   pval
## Full     3 48.24 52.64 49.10 -21.12
## Reduced  2 62.34 65.27 62.76 -29.17 16.10 <.0001
```

The full (three-level) model wins: lower AIC/BIC, and the likelihood-ratio test is significant ($\chi^2_1 = 16.1$, $p < .001$). The extra parameter is justified — modelling the nesting improved the pooled estimate.

One caveat the book stresses: **keep the third level on theoretical grounds even when `anova` does not favour it**, if you *know* effects are dependent (e.g. multiple effects per trial). A non-significant test then just means within-study effects were largely homogeneous — not independent. Dropping level 3 is only clearly safe when the cluster variable is substantively optional (e.g. a cultural region that turns out not to matter).

!!! tip "▶ Verifying a meta-analysis"
    - **Check the `random` formula's slash order.** It must be `~ 1 | cluster/effect` with the *cluster* (study) on the **left**. Reversed nesting silently models the wrong structure — verify against how the data are actually grouped.
    - **Are BOTH variance components reported?** A three-level result should quote $\tau^2_{\text{Level 2}}$ *and* $\tau^2_{\text{Level 3}}$ (or the multilevel $I^2$ split). If a paper only reports one heterogeneity number, the level structure is unclear — ask for the distribution across levels.
    - **Look at where the variance lives.** A large level-2 (within-study) $I^2$ means outcomes/timepoints within a trial disagree a lot — a flat pool would have buried that. If level-2 variance is substantial and someone pooled two-level anyway, the CI is too narrow.
    - **Estimator sanity:** with `rma.mv` expect `REML` (or `ML`); a claim of "Paule–Mandel / DerSimonian–Laird three-level model" is a red flag — those do not apply to `rma.mv`.
    - **Was the two-level comparison done?** A good analysis shows the `anova()`/LRT justification, or states the theoretical reason for keeping three levels. Neither present → the level count may be arbitrary.

Next: adding moderators to the three-level model — subgroup analysis without breaking the nesting.


<div class="ep-nav" markdown>

[← The Multilevel Nature of Meta-Analysis](../chapter-10/the-multilevel-nature.md){ .md-button }

[Subgroup Analyses in Three-Level Models →](../chapter-10/subgroups-in-three-level-models.md){ .md-button }

</div>
