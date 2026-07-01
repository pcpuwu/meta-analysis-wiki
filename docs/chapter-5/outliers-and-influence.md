---
summary: '<p>A high I^2 tells you the studies disagree; it does not tell you which studies, or whether one or two of them are quietly steering the whole result.</p><span class="toc-summary__sub">Key ideas</span><p class="toc-summary__chips">not overlap · 63% → 25% · entirely positive · leave-one-out · Baujat plot · heterogeneity</p>'
---
# Outliers & Influential Cases

> **Chapter 5 · Between-Study Heterogeneity** · _AI-generated study companion to Harrer, Cuijpers, Furukawa & Ebert's *Doing Meta-Analysis with R* — not authoritative; trust the book._

<div class="ep-nav" markdown>

[← Assessing Heterogeneity in R (incl. Prediction Intervals)](../chapter-5/assessing-heterogeneity-in-r.md){ .md-button }

[GOSH Plot Analysis →](../chapter-5/gosh-plots.md){ .md-button }

</div>

A high $I^2$ tells you the studies disagree; it does not tell you *which* studies, or whether one or two of them are quietly steering the whole result. That is what outlier and influence analysis is for. The book's rule of thumb is to run these checks whenever **$I^2 > 50\%$** — a deliberately-chosen, *a priori* threshold, not a licence to delete inconvenient studies after seeing the results. For a supplement meta-analysis this is where you find out whether "the evidence says it works" really means "one small enthusiastic trial says it works." Two related-but-distinct ideas run through the lesson:

- **Outlier** — a study whose *effect size* is extreme (defined by non-overlapping confidence intervals). It may or may not actually move the pooled result.
- **Influential case** — a study that, *when removed*, substantially changes the pooled effect or the heterogeneity, regardless of how extreme its effect looks. Outliers are often influential, but not always, and an unremarkable-looking study can be highly influential (usually because it has a huge weight).

## Basic outlier removal — `find.outliers`

The book's simple, "brute-force" outlier rule: a study is an outlier if its 95% CI does **not overlap** the pooled effect's CI — i.e. its upper bound sits below the pooled lower bound (extremely small effect), or its lower bound sits above the pooled upper bound (extremely large effect). The logic is precision-aware: imprecise studies have wide CIs that usually overlap the pool, so only a study that is *both* precise *and* far off gets flagged. `{dmetar}`'s `find.outliers` applies this to a `{meta}` object and re-pools without the flagged studies:

```r
find.outliers(m.gen)
```
```text
## Identified outliers (random-effects model)
## "DanitzOrsillo", "Shapiro et al."
##
## Results with outliers removed
## Number of studies combined: k = 16
##                         SMD           95%-CI    t  p-value
## Random effects model 0.4528 [0.3257; 0.5800] 7.59 < 0.0001
## Prediction interval         [0.1693; 0.7363]
##  tau^2 = 0.0139 [0.0000; 0.1032]; I^2 = 24.8% [0.0%; 58.7%]
##  Q = 19.95, d.f. = 15, p = 0.1739
```

Two studies flagged; the function zeroes their weights and re-pools. The impact is dramatic: $I^2$ falls **63% → 25%**, the $\tau^2$ CI now includes zero, the $Q$-test goes non-significant, and — crucially — the prediction interval $[0.17, 0.74]$ is now **entirely positive**. Removing two studies converted an uninterpretable pooled effect into a robust one. That is exactly why you check.

## Leave-one-out and the influence diagnostics

Outlier removal only asks "is the effect extreme?" Influence analysis asks the deeper question — "does the *result depend on* this study?" — via the **leave-one-out** method: refit the meta-analysis $K$ times, each time dropping one study, and watch what moves. `{dmetar}`'s `InfluenceAnalysis` runs all of this at once (set `random = TRUE`, since it defaults to fixed-effect):

```r
m.gen.inf <- InfluenceAnalysis(m.gen, random = TRUE)
```

### The Baujat plot

```r
plot(m.gen.inf, "baujat")
```

![Baujat plot: each study's contribution to overall Q-heterogeneity on the x-axis versus its leave-one-out influence on the pooled effect on the y-axis.](baujat_col_sep.png){ .slide }
_Baujat plot of the ThirdWave analysis — contribution to heterogeneity (x) vs. influence on the pooled effect (y) — Fig. 5.x, *Doing Meta-Analysis with R* (Harrer et al.)._
{ .slide-cap }

A **Baujat plot** puts each study's contribution to overall **heterogeneity** ($Q$) on the **x-axis** and its **influence on the pooled effect** (a standardized leave-one-out difference) on the **y-axis**. Read it by corner: studies far **right** drive the heterogeneity; studies in the **upper-right** drive *both* heterogeneity and the effect — the ones to worry about. Here "DanitzOrsillo" and "Shapiro et al." sit far right: they inflate heterogeneity substantially but, being small, don't hugely move the pooled effect.

### The influence-diagnostics panel

```r
plot(m.gen.inf, "influence")
```

![Grid of leave-one-out influence diagnostics per study: externally standardized residuals, DFFITS, Cook's distance, covariance ratio, leave-one-out tau-squared and Q, hat value and weight.](influence_col_sep.png){ .slide }
_Influence diagnostics (Viechtbauer & Cheung) for each study — Fig. 5.x, *Doing Meta-Analysis with R* (Harrer et al.)._
{ .slide-cap }

Each small panel flags a study from a different angle (all leave-one-out based):

- **Externally standardized residuals** ($t_k$) — how far study $k$ sits from the pooled effect computed *without* it, standardized by all three variance sources (its sampling variance, the external $\tau^2$, and the imprecision of the external mean). Large $\Rightarrow$ it doesn't "fit in."
- **DFFITS** — how much the pooled effect shifts (in SDs) when $k$ is dropped.
- **Cook's distance ($D_k$)** — like DFFITS but squared, so always positive; same pattern across studies.
- **Covariance ratio** — variance of the pooled effect without $k$ over the original; **below 1** means removing $k$ makes the estimate *more precise*.
- **Leave-one-out $\tau^2$ and $Q$** — heterogeneity if $k$ is removed; *lower is desirable* (a big drop points to a heterogeneity driver).
- **Hat value and study weight** — leverage; the hat value is essentially the study weight, so their patterns are identical.

The function flags a study red if any of three rules-of-thumb trip: $\mathrm{DFFITS}_k > 3\sqrt{1/(k-1)}$, $D_k > 0.45$, or $\mathrm{hat}_k > 3/k$. Here only "DanitzOrsillo" formally trips, but "Shapiro et al." spikes almost as hard — the book notes you could reasonably treat both as influential. These are the *same* two studies the Baujat plot and the outlier rule identified — a reassuring convergence.

### Leave-one-out forest plots

```r
plot(m.gen.inf, "es")   # sorted by recomputed pooled effect
plot(m.gen.inf, "i2")   # sorted by recomputed I^2
```

![Two leave-one-out forest plots: recomputed pooled effect (sorted by effect) and recomputed I-squared (sorted by heterogeneity), each against the original pooled estimate.](forestesi2_col_sep.png){ .slide }
_Leave-one-out results — pooled effect and $I^2$ with each study omitted in turn — Fig. 5.x, *Doing Meta-Analysis with R* (Harrer et al.)._
{ .slide-cap }

Each row is the analysis with one study removed; the shaded band is the original pooled effect and CI. The **effect-sorted** plot shows the pooled effect drops most when the two high-effect outliers are omitted; the **$I^2$-sorted** plot shows heterogeneity bottoms out when those same two are removed — confirming they are the "culprits." The book's conclusion: report a **sensitivity analysis** excluding them, don't silently delete them from the main result.

!!! tip "▶ Verifying a meta-analysis"
    - **No outlier/influence check despite $I^2 > 50\%$ → flag.** The book's own threshold; a heterogeneous pooled supplement effect with no robustness check is unverified.
    - **Studies removed with no stated rule → reject.** Removing cases *after* seeing the results, without an a-priori criterion, is researcher-agenda bias. Demand the pre-specified rule.
    - **Result flips when one study is dropped → the finding *is* that study.** If significance or direction depends on a single trial (check the leave-one-out forest plot), the evidence is fragile — say so.
    - **Outlier ≠ influential — don't conflate.** A flagged extreme effect that barely moves the pool is low-stakes; an unremarkable study with huge weight that swings the result is the real risk. Read DFFITS/Cook's distance, not just effect size.
    - **Sensitivity analysis absent → ask for the two-row table.** Main result vs. influential-cases-removed, with $I^2$ and prediction intervals for both, is the expected reporting.

Next: **GOSH plots** — going beyond leave-one-out to fit *every subset* of studies and reveal hidden effect-size populations.


<div class="ep-nav" markdown>

[← Assessing Heterogeneity in R (incl. Prediction Intervals)](../chapter-5/assessing-heterogeneity-in-r.md){ .md-button }

[GOSH Plot Analysis →](../chapter-5/gosh-plots.md){ .md-button }

</div>
