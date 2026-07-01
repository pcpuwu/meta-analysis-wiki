---
summary: '<p>Most publication-bias methods start from one observable proxy: small-study effects. The logic (Borenstein et al. 2011) is a chain of three assumptions.</p><span class="toc-summary__sub">Key ideas</span><p class="toc-summary__chips">small-study effects · funnel plot · inverted · symmetric, inverted funnel · random-effects · bottom-right</p>'
---
# Funnel Plots & Small-Study Effects

> **Chapter 9 · Publication Bias** · _AI-generated study companion to Harrer, Cuijpers, Furukawa & Ebert's *Doing Meta-Analysis with R* — not authoritative; trust the book._

<div class="ep-nav" markdown>

[← What Is Publication Bias?](../chapter-9/what-is-publication-bias.md){ .md-button }

[Egger's Test & Peters' Test →](../chapter-9/eggers-test.md){ .md-button }

</div>

Most publication-bias methods start from one observable proxy: **small-study effects**. The logic (Borenstein et al. 2011) is a chain of three assumptions. (1) *Large* studies cost so much that they get published whatever the result. (2) *Moderate* studies are at some risk of the file drawer, but usually have enough power to hit significance anyway. (3) *Small* studies are the most likely to come out non-significant — and in a small study, **only a very large effect clears $p<0.05$**. So among small studies, only the ones that got lucky with a big effect survive to publication. The mechanism is simple: only significant effects get published, and significance is easier to reach with a big sample, so publication bias bites **hardest at small (high-standard-error) studies**. If that is happening, small studies in your data will show *systematically larger* effects than big ones.

The **funnel plot** is the standard way to look for that pattern. It is a scatter plot of each study's effect size (x-axis) against its standard error (y-axis, **inverted** — high precision at the top, low precision at the bottom). Precision improves as the standard error shrinks, so top-of-plot studies should hug the pooled effect, while the lower studies fan out left and right. With no small-study effects, the cloud forms a roughly **symmetric, inverted funnel** around the pooled effect (the vertical reference line). Because the book built `m.gen` as a random-effects model, the funnel is drawn around the **random-effects** estimate.

![Funnel plot of the ThirdWave data: effect size (SMD) on the x-axis, standard error on the inverted y-axis, with the idealized funnel and the pooled-effect line overlaid.](unnamed-chunk-212-1.png){ .slide }
_Funnel plot, Third-Wave Psychotherapies — *Doing Meta-Analysis with R* (Harrer et al.)._
{ .slide-cap }

Read the ThirdWave funnel and it is **not** symmetric. High-precision studies at the top do cluster near the estimate, but three small studies sit far out in the **bottom-right** with very high effects (Shapiro, Kang, Danitz-Orsillo) — and there is **no mirror image** in the bottom-left: no small studies with low or negative effects to balance them. Worse, the single most precise study (de Vibe) sits *below* the pooled line, with a smaller effect than the funnel predicts. That asymmetry **might** signal publication bias: perhaps those three small studies are the lucky significant survivors, and an "underbelly" of small null studies never got published.

## The contour-enhanced funnel: is the asymmetry in the *significant* zone?

A plain funnel shows asymmetry but not *why*. The **contour-enhanced funnel plot** (Peters et al. 2008) overlays shaded significance regions — usually $p<0.1$, $p<0.05$, $p<0.01$ — so you can see whether the "extra" studies fall in significant territory (consistent with selective publication) or non-significant territory (which points elsewhere).

![Contour-enhanced funnel plot: shaded bands mark the p < 0.1, 0.05, and 0.01 significance regions, showing which studies are significant despite large standard errors.](unnamed-chunk-214-1.png){ .slide }
_Contour-enhanced funnel plot, Third-Wave Psychotherapies — *Doing Meta-Analysis with R* (Harrer et al.)._
{ .slide-cap }

The contours are illuminating: the three outlying small studies are **all significant despite large standard errors**, and there is only one comparable-SE study that is *not* significant. If you imputed the missing left-side mirrors, they would land in the **non-significance region** (or would have to be significantly *negative*) — exactly the pattern selective publication would produce. Among the larger studies the picture is milder, though tellingly almost all sit just shy of the threshold, in the $0.05 < p < 0.1$ band.

## In R

```r
library(meta)

# Plain funnel plot for the m.gen meta-analysis object
meta::funnel(m.gen,
             xlim = c(-0.5, 2),   # x-axis limits (effect size)
             studlab = TRUE)      # label each point with its study
title("Funnel Plot (Third Wave Psychotherapies)")

# Contour-enhanced version: add significance-region shading
col.contour <- c("gray75", "gray85", "gray95")
meta::funnel(m.gen, xlim = c(-0.5, 2),
             contour = c(0.9, 0.95, 0.99),   # = p < 0.1, 0.05, 0.01 regions
             col.contour = col.contour)
legend(x = 1.6, y = 0.01,
       legend = c("p < 0.1", "p < 0.05", "p < 0.01"),
       fill = col.contour)
title("Contour-Enhanced Funnel Plot (Third Wave Psychotherapies)")
```

`contour` takes the *cumulative* thresholds `0.9, 0.95, 0.99`, which map to the $p<0.1, 0.05, 0.01$ bands; `col.contour` shades them; the `legend` call decodes the greys.

## Asymmetry is not proof

This is the load-bearing caveat. Funnel asymmetry has several **benign** explanations besides publication bias (Page et al. 2020):

- **Genuine between-study heterogeneity.** Funnels assume the spread is pure sampling error; if studies estimate *different* true effects, they scatter asymmetrically with no bias at all.
- **Treatment fidelity.** Small trials may deliver the intervention more faithfully, producing genuinely larger effects than sloppier big trials.
- **Study quality.** Low-quality (higher risk-of-bias) studies tend to report bigger effects, and small studies are often the lower-quality ones.
- **Chance.** With few studies, asymmetry can simply happen.

And reading a funnel "by eye" has no rule for *how* asymmetric is too asymmetric — it is inherently subjective. That is why the funnel is a starting hunch, quantified next by Egger's test.

!!! tip "▶ Verifying a meta-analysis"
    - **Funnel drawn but not interrogated?** A symmetric-looking funnel over $k=6$ studies proves nothing — asymmetry tests are underpowered at low $k$ (next lesson). Don't accept "funnel looked fine."
    - **One-sided gap.** In a supplement review, small trials bunched on the *benefit* side with no null/negative mirrors is the file-drawer fingerprint — but demand the **contour** version to confirm they sit in the significant zone.
    - **Asymmetry auto-labelled "publication bias."** Push back: ask whether heterogeneity, treatment fidelity, or risk-of-bias differences (RoB-2) could explain it. If small studies are also the high-RoB ones, the asymmetry may be *quality*, not the file drawer.
    - **Funnel around which estimate?** Confirm it is centred on the random-effects (not fixed) pooled effect if the analysis is random-effects, or the reference line is misleading.

Next: **Egger's and Peters' tests** — turning the eyeball impression of asymmetry into a number with a p-value.


<div class="ep-nav" markdown>

[← What Is Publication Bias?](../chapter-9/what-is-publication-bias.md){ .md-button }

[Egger's Test & Peters' Test →](../chapter-9/eggers-test.md){ .md-button }

</div>
