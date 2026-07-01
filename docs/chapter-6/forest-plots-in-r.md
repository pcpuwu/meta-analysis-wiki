---
summary: '<p>The meta package draws forest plots for you: hand meta::forest any meta meta-analysis object — the output of metagen, metacont, metabin, and friends — and it produces…</p><span class="toc-summary__sub">Key ideas</span><p class="toc-summary__chips">outliers · diamond · red line · prediction interval · Reviewer-relevant · comb.random</p>'
---
# Forest Plots in R

> **Chapter 6 · Forest Plots** · _AI-generated study companion to Harrer, Cuijpers, Furukawa & Ebert's *Doing Meta-Analysis with R* — not authoritative; trust the book._

<div class="ep-nav" markdown>

[← What Is a Forest Plot?](../chapter-6/what-is-a-forest-plot.md){ .md-button }

[Drapery Plots →](../chapter-6/drapery-plots.md){ .md-button }

</div>

The `{meta}` package draws forest plots for you: hand `meta::forest` any `{meta}` meta-analysis object — the output of `metagen`, `metacont`, `metabin`, and friends — and it produces a publication-quality plot with no further fuss. The defaults are already good, but the function has dozens of arguments to reshape it. As an auditor you don't need to memorise them all; you need to know which arguments change *what the plot claims*, because those are the ones a paper's author could use (deliberately or not) to flatter a result.

We'll use the same `m.gen` object from Chapter 4 — the `ThirdWave` random-effects meta-analysis (18 studies of third-wave psychotherapies on student stress, pooled with REML + Knapp–Hartung).

## The default plot

```r
library(meta)
meta::forest(m.gen,
             sortvar = TE,             # sort the rows by effect size (TE = the effect column)
             prediction = TRUE,        # draw the prediction interval under the diamond
             print.tau2 = FALSE,       # suppress the tau^2 annotation (we don't want it here)
             leftlabs = c("Author", "g", "SE"))  # relabel the left-hand columns
```

![Default meta::forest plot of the ThirdWave data: 18 study rows sorted by effect size, grey squares sized by weight with 95%-CI whiskers, a grey pooled diamond at g = 0.58, and a red prediction-interval bar beneath it running from -0.05 to 1.21.](unnamed-chunk-165-1.png){ .slide }
_Default forest plot of `m.gen`, sorted by effect with a prediction interval — Ch. 6.2, *Doing Meta-Analysis with R* (Harrer et al.)._
{ .slide-cap }

Reading it top-down: because we set `sortvar = TE`, the studies climb from Kuhlmann (*g* = 0.10) up to DanitzOrsillo (*g* = 1.79). The three bottom studies (Kang, Shapiro, DanitzOrsillo) sit far out to the right with big squares' whiskers not overlapping the pack — visually obvious **outliers**, and sorting is what made them obvious. The grey **diamond** sits at *g* = 0.58 with CI [0.38, 0.78]. Below it, the thick **red line** is the **prediction interval**, [-0.05, 1.21] — far wider than the diamond, and it crosses zero. That single line reframes the whole result: the *average* effect is clearly positive, but a *future* study could plausibly show no effect at all. The printed heterogeneity ($I^2 = 62.6\%$) is why.

## Arguments that change what the plot says

The book highlights these; the ones that matter to an auditor are marked.

- **`sortvar`** — the variable to sort rows by. `sortvar = TE` orders by effect size (as above); this is what exposes outliers and gradients. **Reviewer-relevant**: an unsorted plot can bury an outlier in the middle of the pack.
- **`comb.fixed`** / **`comb.random`** — whether to show the fixed-effect and/or random-effects pooled estimate. **Reviewer-relevant**: which diamond you're looking at.
- **`text.fixed`** / **`text.random`** — the labels for those diamonds (default `"Fixed effect model"` / `"Random effects model"`).
- **`prediction`** — add the prediction interval. **Reviewer-relevant**: its absence hides how wide the true-effect distribution is.
- **`label.left`** / **`label.right`** — captions on each side of the reference line, e.g. `label.left = "Favors treatment"`. **Reviewer-relevant**: mislabelled sides invert the reader's interpretation.
- **`smlab`** — a header above the plot naming the effect-size metric (here "Standardised Mean Difference").
- **`xlim`** — the x-axis limits, or `"s"` for a symmetric axis. **Reviewer-relevant**: a hand-picked `xlim` can push an outlier off-screen or squeeze the studies so they *look* consistent.
- **`ref`** — the reference line's position (0 or 1 by default, depending on the summary measure). **Reviewer-relevant**: a wrong `ref` mislocates "no effect."
- **`leftcols`** / **`rightcols`** — which columns to show on each side. Built-ins include `"studlab"` (label), `"effect"`, and `"effect.ci"` (effect + CI); you can also name any column from the original data frame.
- **`leftlabs`** / **`rightlabs`** — the headers for those columns.
- **`print.I2`** / **`print.tau2`** (and `print.I2.ci`, `print.tau`) — whether to annotate $I^2$ and $\tau^2$. **Reviewer-relevant**: dropping both hides the heterogeneity story.
- **`col.square`** / **`col.diamond`** / **`col.predict`** — cosmetic colours.

### Adding a custom column (risk of bias)

Because `metagen` stashed the whole `ThirdWave` data frame inside `m.gen`, you can surface any of its columns. The `RiskOfBias` column drops straight in via `leftcols`:

```r
meta::forest(m.gen,
             sortvar = TE,
             prediction = TRUE,
             print.tau2 = FALSE,
             leftcols = c("studlab", "TE", "seTE", "RiskOfBias"),
             leftlabs = c("Author", "g", "SE", "Risk of Bias"))
```

![The same forest plot with an added 'Risk of Bias' column showing high/low per study.](unnamed-chunk-167-1.png){ .slide }
_Forest plot with a risk-of-bias column — Ch. 6.2, *Doing Meta-Analysis with R* (Harrer et al.)._
{ .slide-cap }

Now each row carries its quality rating. This is worth doing as a reviewer's lens: scan whether the studies sitting furthest right (the outliers driving the effect up) are the "high" risk-of-bias ones — here DanitzOrsillo and Shapiro are both `high`, which is exactly the pattern that should make you cautious.

## Pre-packaged layouts: JAMA and RevMan5

Two `layout` presets reproduce the house styles of major venues, so you don't have to set the arguments by hand:

```r
meta::forest(m.gen, layout = "JAMA")     # Journal of the American Medical Association style
```

![JAMA-layout forest plot: alphabetised studies, boxed navy squares, effect+CI in a single column, a light-blue Total diamond and a red prediction-interval bar.](unnamed-chunk-169-1.png){ .slide }
_`layout = "JAMA"` — Ch. 6.2.1, *Doing Meta-Analysis with R* (Harrer et al.)._
{ .slide-cap }

```r
meta::forest(m.gen, layout = "RevMan5")  # Cochrane Review Manager 5 style
```

![RevMan5-layout forest plot: red squares, a black Total diamond, full heterogeneity line (Tau^2, Chi^2, df, I^2) at the bottom, mirrored 'IV, Random, 95% CI' header.](unnamed-chunk-171-1.png){ .slide }
_`layout = "RevMan5"` — Ch. 6.2.1, *Doing Meta-Analysis with R* (Harrer et al.)._
{ .slide-cap }

The **JAMA** layout alphabetises the studies and folds effect + CI into one column; the **RevMan5** layout mirrors Cochrane's Review Manager, printing the full heterogeneity line ($\tau^2$, $\chi^2$, df, $I^2$) at the foot. Same data, same diamond at 0.58 [0.38, 0.78], same prediction interval — only the dressing changes.

## Saving the plot

Unlike base-R or `{ggplot2}` graphics, `meta::forest` output is **not** auto-rescaled on save, so plots often come out clipped and you must set `width`/`height` yourself. The pattern is: open a graphics device, draw, then `dev.off()` to flush it to disk.

```r
png(file = "forestplot.png", width = 2800, height = 2400, res = 300)  # open the device
meta::forest(m.gen,
             sortvar = TE,
             prediction = TRUE,
             print.tau2 = FALSE,
             leftlabs = c("Author", "g", "SE"))
dev.off()                                                             # write the file
```

Swap `png(...)` for `pdf(file = "forestplot.pdf", width = 8, height = 7)` or `svg(file = "forestplot.svg", width = 8, height = 7)` for the other formats — same three-line sandwich, the middle `forest` call unchanged. If a saved plot is cut off on the edges, enlarge `width`/`height` and redraw.

!!! tip "▶ Verifying a meta-analysis"
    - **Was the plot sorted?** An unsorted forest plot can hide an outlier mid-column. Re-draw with `sortvar = TE` (or ask the authors to) and see if the tidy story survives.
    - **Check the x-axis limits.** A hand-set `xlim` that clips a far-out study, or squeezes the axis so wide CIs look tight, is a red flag — request the symmetric/default axis. Confirm `ref` is at 0 for differences, 1 for ratios.
    - **Is the prediction interval shown?** If `prediction` was left off, the plot overstates certainty. For the `ThirdWave` data the diamond [0.38, 0.78] looks decisive but the prediction interval [-0.05, 1.21] crosses zero — demand it whenever $I^2$ is non-trivial.
    - **Cross the risk-of-bias column against the outliers.** If the studies pulling the pooled effect furthest are the high-risk-of-bias ones, the effect may be a bias artefact — add `RiskOfBias` via `leftcols` and look.
    - **A different `layout` is not different evidence.** JAMA vs RevMan5 is cosmetic; the diamond and heterogeneity numbers must match across styles. If a paper's forest plot numbers don't reconcile with its text, trust neither until they do.

Next: **drapery plots** — what you see when you stop fixing the significance threshold at 0.05 and plot the whole p-value curve instead.


<div class="ep-nav" markdown>

[← What Is a Forest Plot?](../chapter-6/what-is-a-forest-plot.md){ .md-button }

[Drapery Plots →](../chapter-6/drapery-plots.md){ .md-button }

</div>
