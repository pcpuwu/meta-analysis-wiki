---
summary: '<p>Leave-one-out analysis removes studies one at a time. But heterogeneity is sometimes caused by a combination of studies — two subgroups that only reveal themselves whe…</p><span class="toc-summary__sub">Key ideas</span><p class="toc-summary__chips">GOSH plots · every possible subset · distinct clusters · 1 million randomly selected · fixed-effect · bimodal</p>'
---
# GOSH Plot Analysis

> **Chapter 5 · Between-Study Heterogeneity** · _AI-generated study companion to Harrer, Cuijpers, Furukawa & Ebert's *Doing Meta-Analysis with R* — not authoritative; trust the book._

<div class="ep-nav" markdown>

[← Outliers & Influential Cases](../chapter-5/outliers-and-influence.md){ .md-button }

[What Is a Forest Plot? →](../chapter-6/what-is-a-forest-plot.md){ .md-button }

</div>

Leave-one-out analysis removes studies *one at a time*. But heterogeneity is sometimes caused by a *combination* of studies — two subgroups that only reveal themselves when you look at many study mixtures at once. **GOSH plots** (Graphic Display of Study Heterogeneity, Olkin et al. 2012) are the tool for that. The idea is brute-force and beautiful: fit the *same* meta-analysis to **every possible subset** of the studies, then plot each subset as one dot — pooled effect on the x-axis, heterogeneity on the y-axis. The resulting cloud reveals structure that no single summary statistic can: if the dots form **distinct clusters**, your data likely contains more than one effect-size "population," and a subgroup analysis is warranted. If they form one symmetric blob, the studies are homogeneous.

## The formula — the combinatorics

For $K$ studies there are $2^{K-1}$ possible subsets to fit (the book's figure). This is why GOSH is *computationally expensive*: at $K = 18$ that is already ~130,000 models, and it explodes from there. The `{metafor}` implementation therefore caps the work at a maximum of **1 million randomly selected** models rather than fitting all subsets when $K$ is large.

- $K$ — number of studies.
- $2^{K-1}$ — number of study-subset models fitted (each becomes one point in the plot).

What the plot is telling us: each dot is a *what-if* meta-analysis on some subset. A dot's x-position is that subset's pooled effect; its y-position is that subset's heterogeneity ($I^2$ or $\tau^2$). Sweep across all subsets and the *shape* of the cloud exposes whether the studies pull together or split apart.

!!! note "Simplify"
    Leave-one-out asks "what if I drop *this one* study?" ($K$ models). GOSH asks "what if I keep *any* combination of studies?" (up to $2^{K-1}$ models). Because it explores every mixture, GOSH can surface a two-population split that leave-one-out misses — dropping any single study still leaves both populations in the pool, so the effect barely moves; only looking at *subsets* that isolate one population reveals the two clusters.

## Building the plot in R

`gosh` lives in `{metafor}`, so you first convert the `{meta}` object into a `{metafor}` `rma` object, then fit and plot:

```r
library(metafor)

# Translate the {meta} object into a {metafor} rma object
m.rma <- rma(yi = m.gen$TE,          # effect sizes
             sei = m.gen$seTE,       # their standard errors
             method = m.gen$method.tau,  # carry over the tau^2 estimator (here REML)
             test = "knha")          # keep the Knapp-Hartung adjustment

res.gosh <- gosh(m.rma)              # fit all (up to 1e6) subset models -- can take hours
plot(res.gosh, alpha = 0.01)         # low alpha: dense regions show where dots pile up
```

Two gotchas the book flags: if the original analysis was **fixed-effect**, you cannot copy `method.tau` — set `method = "FE"` in `rma` instead. And the low `alpha = 0.01` matters: with so many overlapping dots, near-transparent points let the *density* (the clusters) show through.

![GOSH plot: each dot is one subset meta-analysis, pooled effect on x, I-squared heterogeneity on y, forming a main high-effect cluster with a comet-like lower-heterogeneity tail.](gosh0_sep.png){ .slide }
_GOSH plot of the ThirdWave analysis — a bimodal, right-skewed heterogeneity pattern with a "comet-like" tail — Fig. 5.x, *Doing Meta-Analysis with R* (Harrer et al.)._
{ .slide-cap }

The book reads this plot as **bimodal**: most subsets cluster at relatively *high* effect and *high* heterogeneity, but a second group of subsets has much *lower* $I^2$ *and* a smaller pooled effect — producing a "comet-like tail." That split is the visual signature of a subset of studies pulling the effect up and the heterogeneity with it. The natural next question: *which* studies cause the pattern?

## Finding the culprit studies — `gosh.diagnostics`

`{dmetar}`'s `gosh.diagnostics` answers that by running **three unsupervised clustering algorithms** on the GOSH cloud — $k$-means, **DBSCAN** (density-based), and **Gaussian mixture models** — then reporting which studies are over-represented in each cluster. A study that dominates a high-heterogeneity cluster is a likely *cause* of the heterogeneity.

```r
res.gosh.diag <- gosh.diagnostics(res.gosh,
                                  km.params = list(centers = 2),        # k-means: look for 2 clusters
                                  db.params = list(eps = 0.08,          # DBSCAN neighborhood radius
                                                   MinPts = 50))        # min points to form a cluster
res.gosh.diag
```
```text
##  - Number of K-means clusters detected: 2
##  - Number of DBSCAN clusters detected: 4
##  - Number of GMM clusters detected: 7
##  Identification of potential outliers
##  - K-means: Study 3, Study 16
##  - DBSCAN: Study 3, Study 4, Study 16
##  - Gaussian Mixture Model: Study 3, Study 4, Study 11, Study 16
```

The three algorithms disagree on cluster *count* (expected — each segments differently), but converge on a short list of culprits: **studies 3, 4, and 16**. Plotting shows *why*:

```r
plot(res.gosh.diag)
```

![Cluster solutions from each algorithm and the imbalance each study contributes, used to compute a per-study Cook's distance.](gosh1_col_sep.png){ .slide }
_GOSH diagnostics — clustering solutions and per-study cluster imbalance — Fig. 5.x, *Doing Meta-Analysis with R* (Harrer et al.)._
{ .slide-cap }

![GOSH plots with the subsets containing a given study shaded, showing study 3 sits in high-heterogeneity high-effect subsets while study 4 pulls toward lower average effect.](gosh2_col_sep.png){ .slide }
_GOSH diagnostics — subsets containing each flagged study highlighted — Fig. 5.x, *Doing Meta-Analysis with R* (Harrer et al.)._
{ .slide-cap }

The highlighted views show subsets *containing* study 3 land almost entirely in the high-heterogeneity/high-effect cluster; study 4's subsets skew toward a *smaller* average effect; study 16 resembles study 3 but more dispersed. Re-fitting without the three:

```r
update(m.gen, exclude = c(3, 4, 16)) %>% summary()
##  Random effects model 0.4819 [0.3595; 0.6043]
##  Prediction interval         [0.3586; 0.6053]
##  tau^2 < 0.0001 [0.0000; 0.0955]; I^2 = 4.6% [0.0%; 55.7%]
##  Q = 14.67, d.f. = 14, p = 0.4011
```

Heterogeneity collapses — $\tau^2 \approx 0$, $I^2 = 4.6\%$ — while the effect ($g = 0.48$) stays in the same ballpark as the original 0.58. Studies 3 and 16 are again "DanitzOrsillo" and "Shapiro et al." (the earlier outliers); study 4 is "de Vibe" — *not* an extreme effect, but a **high-weight** study (narrow CIs) pulling below the mean, which is exactly why leave-one-out and outlier rules missed it but GOSH caught it. The book's takeaway: the original average was **not badly biased** by these studies, but the near-total collapse of heterogeneity confirms they were its source.

!!! tip "▶ Verifying a meta-analysis"
    - **Multimodal GOSH cloud → demand a subgroup analysis.** Distinct clusters mean more than one effect-size population; a single pooled supplement effect over two populations is misleading. Ask what distinguishes the clusters (dose? population? risk of bias?).
    - **High-weight study driving heterogeneity → check it hardest.** GOSH's value is catching influential *non-outliers* (like "de Vibe"). A precise study pulling the pool deserves the closest data audit — verify its extracted effect and SE.
    - **Studies excluded on GOSH evidence but no sensitivity table → challenge.** As with influence analysis, exclusions must be shown as a *sensitivity* result (main vs. reduced), never silently baked into the headline.
    - **GOSH run on a fixed-effect model without `method = "FE"` → invalid setup.** The translation to `rma` is a known trap; confirm the estimator matches the original analysis.
    - **Clustering parameters tuned until a study was flagged → discount.** `eps`, `MinPts`, and `centers` are adjustable; a result that only appears under one hand-picked setting is not robust.

This closes the heterogeneity chapter: from *measuring* between-study variance to *locating* the studies that cause it. Next chapter: **forest plots** — visualizing the pooled effect and every study behind it.


<div class="ep-nav" markdown>

[← Outliers & Influential Cases](../chapter-5/outliers-and-influence.md){ .md-button }

[What Is a Forest Plot? →](../chapter-6/what-is-a-forest-plot.md){ .md-button }

</div>
