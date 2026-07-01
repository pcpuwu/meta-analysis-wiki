---
summary: '<p>A forest plot has one quiet limitation: every confidence interval it draws is pinned to a single significance threshold — conventionally p &lt; 0.05.</p><span class="toc-summary__sub">Key ideas</span><p class="toc-summary__chips">drapery plot · p-value functions · point estimate · narrow, steep · wide, shallow · thick red curve</p>'
---
# Drapery Plots

> **Chapter 6 · Forest Plots** · _AI-generated study companion to Harrer, Cuijpers, Furukawa & Ebert's *Doing Meta-Analysis with R* — not authoritative; trust the book._

<div class="ep-nav" markdown>

[← Forest Plots in R](../chapter-6/forest-plots-in-r.md){ .md-button }

[The Fixed-Effects (Plural) Model →](../chapter-7/the-fixed-effects-plural-model.md){ .md-button }

</div>

A forest plot has one quiet limitation: every confidence interval it draws is pinned to a *single* significance threshold — conventionally $p < 0.05$. You look at whether a study's whisker crosses the reference line and you declare it "significant" or "not." But 0.05 is an arbitrary line in the sand, and years of argument over p-values and the replication crisis have made statisticians wary of leaning on it. A **drapery plot** (Rücker & Schwarzer, 2021) sidesteps the problem by drawing the *whole* p-value curve for each study instead of a single interval — so you can read the evidence at any threshold you like.

## What the curves are

Drapery plots are built on **p-value functions**. Instead of computing just the 95% CI, a p-value function gives a continuous curve: for every candidate effect-size value on the x-axis, it shows the p-value (or test statistic) you'd get if that value were the null. Draw one such curve per study, plus one for the pooled average effect, and you get a canopy of upside-down-V shapes — the "drapery."

The axes:
- **x-axis** — the effect-size metric (here, the Standardised Mean Difference).
- **y-axis** — the assumed p-value (from 1 at the peak down toward 0).

```r
drapery(m.gen,
        labels = "studlab",   # print study labels at the peaks
        type = "pval",        # y-axis = p-value (vs. the default "zvalue" test statistic)
        legend = FALSE)       # suppress the legend
```

![Drapery plot of the ThirdWave meta-analysis: one upside-down-V p-value curve per study labelled at its peak, a thick red curve for the pooled random-effects estimate, a blue shaded prediction-interval band, and dashed horizontal lines at p = 0.1, 0.05, 0.01 (90/95/99% CI).](unnamed-chunk-176-1.png){ .slide }
_Drapery plot of `m.gen` — Ch. 6.3, *Doing Meta-Analysis with R* (Harrer et al.)._
{ .slide-cap }

## How to read it

Take one curve at a time. Its **peak** sits at $p = 1$ (top of the y-axis) directly above that study's exact **point estimate** — the effect value most consistent with its data. As you slide *down* the y-axis, the p-value shrinks and the curve spreads outward: the two x-values where a curve crosses a given horizontal level are the endpoints of the confidence interval *at that confidence level*. The plot draws dashed horizontal reference lines at $p = 0.1$, $0.05$, and $0.01$ — i.e. the 90%, 95%, and 99% CIs — so you can read off an interval at whichever threshold you care about, not just 0.05. A **narrow, steep** V is a precise study; a **wide, shallow** V is an imprecise one — the same information the whisker length carried in the forest plot, but now shown across every threshold at once.

Two elements summarise the pooled result:
- The **thick red curve** is the average effect under the random-effects model. Its peak sits at the pooled estimate ($g \approx 0.58$). Because that curve only reaches the x-axis (i.e. touches "SMD = 0") when the p-value is already tiny — below 0.01 — you can be quite confident the pooled effect is genuinely greater than zero.
- The **shaded band** is the **prediction interval**. As in the forest plot, it is noticeably wider than the pooled curve's confidence interval — the honest reminder that a future study's true effect could land well outside the tidy summary.

The same three studies that stood out as outliers in the forest plot — Kang, Shapiro, DanitzOrsillo — again sit far to the right, their peaks separated from the main cluster, and here rendered in light grey so the eye reads them as detached.

## What it adds over a forest plot

A drapery plot's value is that it refuses to reduce each study to a yes/no at 0.05. You can eyeball how the significance verdict would change if you moved the threshold, and you can see the pooled effect's robustness — how far the red curve has to fall before it admits zero — directly. What it *loses* is the effect-size data table: the drapery gives you no tidy list of point estimates, CIs, and weights, so it can't stand in for a forest plot when someone needs to reproduce your pooling.

That is exactly the authors' recommendation: use a drapery plot **in addition to**, not instead of, a forest plot. The forest plot remains the reproducible record; the drapery plot is the supplement that shows the threshold-dependence a forest plot hides.

!!! tip "▶ Verifying a meta-analysis"
    - **Where does the pooled (red) curve reach zero?** If it touches the reference value only at a very small p (well below 0.05), the effect is robust to the threshold. If it grazes zero near $p = 0.05$, the "significant" pooled result is fragile — a slightly stricter threshold would flip it.
    - **Is the prediction band drawn, and how wide?** A shaded band far wider than the pooled curve says heterogeneity is large — the same caution the forest-plot prediction interval gives. A drapery plot presented *without* the prediction band understates uncertainty.
    - **Do the outliers show up here too?** Studies whose peaks sit far from the cluster (Kang, Shapiro, DanitzOrsillo) are the same ones inflating the pooled effect. If those detached curves are also the high-risk-of-bias studies, treat the pooled estimate sceptically.
    - **Drapery instead of forest?** If a report shows *only* a drapery plot, ask for the forest plot too — the drapery omits the per-study effect/CI/weight table needed to audit and reproduce the pooling.

Next chapter: **subgroup analyses** — splitting the studies to ask whether the effect differs by population, dose, or design.


<div class="ep-nav" markdown>

[← Forest Plots in R](../chapter-6/forest-plots-in-r.md){ .md-button }

[The Fixed-Effects (Plural) Model →](../chapter-7/the-fixed-effects-plural-model.md){ .md-button }

</div>
