---
summary: '<p>Once you have pooled your effect sizes (Chapter 4) and measured their heterogeneity (Chapter 5), you need a way to show the result — and the forest plot is the near-un…</p><span class="toc-summary__sub">Key ideas</span><p class="toc-summary__chips">forest plot · square · weight · diamond · no effect · reference line</p>'
---
# What Is a Forest Plot?

> **Chapter 6 · Forest Plots** · _AI-generated study companion to Harrer, Cuijpers, Furukawa & Ebert's *Doing Meta-Analysis with R* — not authoritative; trust the book._

<div class="ep-nav" markdown>

[← GOSH Plot Analysis](../chapter-5/gosh-plots.md){ .md-button }

[Forest Plots in R →](../chapter-6/forest-plots-in-r.md){ .md-button }

</div>

Once you have pooled your effect sizes (Chapter 4) and measured their heterogeneity (Chapter 5), you need a way to *show* the result — and the **forest plot** is the near-universal way to do it. In one picture it lays out every study's observed effect, the confidence interval around it, how much weight that study carried, and the pooled effect that ties them together. That is exactly the picture a reviewer scans first: it tells you at a glance whether the studies agree, how precise each one is, and whether the summary is really driven by the whole body of evidence or by one loud study. If you only learn to read one meta-analysis graphic, make it this one.

## Anatomy of the plot

The book's labelled schematic names every moving part. Read it left-to-right, then top-to-bottom.

![Labelled anatomy of a forest plot: study names on the left, one row per study, squares and whisker lines in the centre, numeric effect-size data on the right, and the pooled diamond at the bottom.](forest_sep.png){ .slide }
_Key elements of a forest plot — Fig. 6.1, *Doing Meta-Analysis with R* (Harrer et al.)._
{ .slide-cap }

Working through the elements the figure calls out:

- **Study name** (far left) — one row per included study. Here they're generic (`Study 1`…`Study 8`); in a real plot they're author + year.
- **Observed study effect size** — the little **square** marks each study's point estimate on the x-axis. In this figure the effects climb from 0.18 up to 0.72, so the squares march rightward down the column.
- **Study weight (the square's size)** — the *area* of the square encodes the study's **weight** (the same inverse-variance weight from Chapter 4). Bigger square = more weight = more influence on the pooled result. Notice `Study 1` has the fattest square and holds 22.1% of the weight, while `Study 7` has the smallest and holds 6.8%. Size, not position, carries this information — an easy thing to overlook.
- **Study confidence interval (the whisker line)** — the horizontal line through each square is the study's 95% CI. A short line = a precise study; a long line = an imprecise one. Precise studies also get bigger squares, so wide whiskers and tiny squares travel together.
- **Effect-size data** (right-hand columns) — the numbers behind the picture: the point estimate, its 95% CI in brackets, and the weight as a percentage. Convention says a forest plot should print these so a reader can reproduce your pooling.
- **Pooled effect (the diamond)** — at the bottom, a **diamond** marks the average effect. Its horizontal *centre* is the pooled point estimate; its *width* is the pooled effect's confidence interval. In the figure it sits at 0.42 with CI [0.28, 0.56] — much narrower than any single study, because pooling buys precision.
- **The reference line** — the vertical dashed line at the value of **no effect**. Studies whose whiskers cross it are individually non-significant. Where the pooled diamond sits relative to this line is the headline answer.

## The reference line and the x-axis scale

The **reference line** deserves its own note because it is where "did this work?" gets decided. For a difference-type effect (a mean difference, an SMD/Hedges' *g*), no effect is **0**, so the line sits at 0. But when the summary measure is a **ratio** — an odds ratio or risk ratio — no effect is **1**, and the reference line moves to 1.

Ratios also change the *scale*. Difference measures are plotted on a plain linear axis. Ratios are conventionally plotted on a **logarithmic** x-axis, so that values above and below 1 are spaced symmetrically. This matches how ratios actually behave: the "opposite" of a risk ratio of 0.50 is 2.0, not 1.5 — halving and doubling are mirror images, and only a log scale draws them that way. If you see a ratio meta-analysis on a linear axis, the geometry is lying to you about symmetry.

## What the pooled diamond adds

The single most useful habit is to compare the diamond to the individual squares. If the diamond sits comfortably to one side of the reference line and its width is narrow, the evidence is coherent and precise. If the studies are scattered far apart along the x-axis, that visual spread *is* heterogeneity — and a good forest plot will print a heterogeneity measure such as $I^2$ or $\tau^2$ to quantify what your eye already noticed. As the next lessons show, `{meta}` can also draw a **prediction interval** — a separate line under the diamond showing the range a *future* study's true effect might fall in, which is usually much wider than the diamond and a more honest summary when heterogeneity is high.

!!! tip "▶ Verifying a meta-analysis"
    - **Read the square sizes, not just the positions.** If one study's square dwarfs the rest, that study is driving the pooled effect — check its weight percentage and ask whether the "meta-analysis" is really one big trial with company.
    - **Check where the reference line is.** For an odds/risk ratio it must be at 1 (not 0), and the x-axis should be logarithmic. A ratio plotted on a linear axis with a reference line at 0 is mislabelled — distrust the figure.
    - **Diamond narrower than every whisker?** Good — that's pooling buying precision. But a narrow diamond with widely scattered squares hides heterogeneity; look for a printed $I^2$/$\tau^2$ and, ideally, a prediction interval.
    - **No effect-size table on the plot?** You can't audit weights or CIs you can't see. A forest plot missing its numeric columns is a presentation, not evidence.

Next: how to actually *draw* this in R with `meta::forest`, and how each argument changes what the plot shows.


<div class="ep-nav" markdown>

[← GOSH Plot Analysis](../chapter-5/gosh-plots.md){ .md-button }

[Forest Plots in R →](../chapter-6/forest-plots-in-r.md){ .md-button }

</div>
