---
summary: '<p>This is the effect size your supplement→outcome pipeline will meet most often. A randomized trial gives a treatment group and a control group, each with a mean, an SD,…</p><span class="toc-summary__sub">Key ideas</span><p class="toc-summary__chips">raw mean difference · different · standardized · Raw between-group mean difference · regardless of the original scale · comparability</p><span class="toc-summary__sub">Key formulas</span><div class="toc-summary__math"><span class="arithmatex">\(\text{MD}_{\text{between}} = \bar{x}_1 - \bar{x}_2 \qquad SE_{\text{MD}} = s_{\text{pooled}}\sqrt{\frac{1}{n_1}+\frac{1}{n_2}}\)</span><span class="arithmatex">\(\text{SMD}_{\text{between}} = \frac{\bar{x}_1 - \bar{x}_2}{s_{\text{pooled}}} \qquad SE_{\text{SMD}} = \sqrt{\frac{n_1+n_2}{n_1 n_2} + \frac{\text{SMD}^2_{\text{between}}}{2(n_1+n_2)}}\)</span></div>'
---
# (Standardized) Mean Differences

> **Chapter 3 · Effect Sizes** · _AI-generated study companion to Harrer, Cuijpers, Furukawa & Ebert's *Doing Meta-Analysis with R* — not authoritative; trust the book._

<div class="ep-nav" markdown>

[← Single-Group Measures: Means, Proportions, Correlations](../chapter-3/single-group-effect-sizes.md){ .md-button }

[Risk Ratios & Odds Ratios →](../chapter-3/risk-and-odds-ratios.md){ .md-button }

</div>

This is the effect size your supplement→outcome pipeline will meet most often. A randomized trial gives a treatment group and a control group, each with a mean, an SD, and a sample size; the effect is *how far apart the two means are*. When every study measured the outcome on the **same** scale (mg/dL, kilograms, HbA₁c), you can pool the **raw mean difference**. When they used **different** scales — three different depression questionnaires, say — you must first divide by the spread to get a **standardized** mean difference, so the studies become commensurable.

## The formula

**Raw between-group mean difference** — usable only when all studies share one scale:

$$\text{MD}_{\text{between}} = \bar{x}_1 - \bar{x}_2 \qquad SE_{\text{MD}} = s_{\text{pooled}}\sqrt{\frac{1}{n_1}+\frac{1}{n_2}}$$

$\bar{x}_1,\bar{x}_2$ are the two group means; $n_1,n_2$ their sizes; $s_{\text{pooled}}$ is the combined SD of both groups:

$$s_{\text{pooled}} = \sqrt{\frac{(n_1-1)s^2_1+(n_2-1)s^2_2}{(n_1-1)+(n_2-1)}}$$

— a sample-size-weighted blend of the two group SDs $s_1,s_2$.

**Standardized mean difference (SMD, a.k.a. Cohen's $d$)** — the raw difference expressed in *units of standard deviation*:

$$\text{SMD}_{\text{between}} = \frac{\bar{x}_1 - \bar{x}_2}{s_{\text{pooled}}} \qquad SE_{\text{SMD}} = \sqrt{\frac{n_1+n_2}{n_1 n_2} + \frac{\text{SMD}^2_{\text{between}}}{2(n_1+n_2)}}$$

Dividing by $s_{\text{pooled}}$ is what makes an SMD of 1 mean "the group means are one SD apart" **regardless of the original scale** — so a trial using scale A and one using scale B can finally be pooled. Cohen's rough conventions: $\text{SMD}\approx0.20$ small, $0.50$ moderate, $0.80$ large. Treat these as loose rules of thumb only: the book notes that for depression treatment even an $\text{SMD}=0.24$ was found clinically important. Prepare **`n.e`, `mean.e`, `sd.e`, `n.c`, `mean.c`, `sd.c`**.

![Two normal curves offset so their means sit exactly one standard deviation apart — a standardized mean difference of 1.](smd_sep.png){ .slide }
_A standardized mean difference of 1, assuming normality and equal SDs/sample sizes — Fig. 3.3, *Doing Meta-Analysis with R* (Harrer et al.)._
{ .slide-cap }

!!! note "Simplify"
    Raw MD keeps the outcome's own units, so it is the more *interpretable* choice — use it when every study shares a scale. SMD trades interpretability for **comparability**: it re-expresses each effect in SDs so mixed-scale studies pool. The price (see the book's "limits of standardization"): an SMD's size depends on the *variability* of that study's sample, so two identical treatments run in a homogeneous vs. a heterogeneous population can report very different SMDs even with the same raw effect.

**Hedges' $g$.** The SMD is biased *upward* in small samples (the effect is a touch overstated when $n$ is small, especially $n \leq 20$). The small-sample correction that fixes it produces **Hedges' $g$** — covered in the next lesson, but flag it here: "SMD" and "Hedges' $g$" are often used loosely, and $g$ is always slightly smaller than the uncorrected $d$.

## Worked example

!!! example "Cohen's d from group means"
    Group 1: mean 50, SD 10, $n=100$. Group 2: mean 60, SD 10, $n=100$. With equal SDs, $s_{\text{pooled}}=10$, so $\text{SMD} = (50-60)/10 = -1.0$ — exactly one pooled SD apart. Its $SE$ works out to $0.15$.

    The sign is **negative** only because group 2's mean is larger. If group 1 is the treatment and lower is better (e.g. fewer cigarettes/week), you'd re-report it as $+1.0$ so readers see a *benefit*. Sign coding is a modelling choice, not a given.

## In R

```r
library(esc)   # {esc} computes effect sizes from summary stats

esc_mean_sd(grp1m = 50,  grp2m = 60,     # the two group means
            grp1sd = 10, grp2sd = 10,    # the two group SDs
            grp1n = 100, grp2n = 100)     # the two group sizes
```
```text
## Effect Size Calculation for Meta Analysis
##      Conversion: mean and sd to effect size d
##     Effect Size:  -1.0000
##  Standard Error:   0.1500
```

`esc_mean_sd` does the pooled-SD arithmetic and the $SE$ formula in one call, returning $d = -1.0$ and $SE = 0.15$. In a full analysis you'd hand the six summary columns straight to `metacont` and let it compute every study's SMD; `esc` is for the one-off or for pre-calculating an effect to feed `metagen`.

!!! tip "▶ Verifying a meta-analysis"
    - **Inconsistent sign coding.** When some scales score "higher = better" and others "lower = better", every effect must be flipped to one convention *before* pooling. A pooled SMD from mixed-direction scales is meaningless — this is the single most common wiring bug in a supplement meta-analysis. Spot-check a few studies' directions.
    - **SMD used when a raw MD would do.** If every trial reported the same unit (all mg/dL), a raw MD is more interpretable and avoids the variance-dependence problem; ask why standardization was applied.
    - **"SMD" that is really $d$, not $g$.** With small trials ($n \leq 20$, common in supplement pilots) an uncorrected $d$ overstates the effect. Confirm the small-sample (Hedges) correction was applied.
    - **SMD differences driven by sample spread, not by the drug.** If one study's SMD is an outlier, check whether its *raw* MD is actually typical but its sample SD was unusually small/large (Cohen's objection) before treating it as a real effect difference.
    - **Within-group (pre–post) effect sizes.** If a study contributes a single-arm before/after SMD when a control arm exists, challenge it — the book advises the *between-group* comparison, since within-group SMDs need an assumed pre–post correlation that is rarely reported.

Next: binary outcomes — **risk ratios and odds ratios**, and why both must be log-transformed before pooling.


<div class="ep-nav" markdown>

[← Single-Group Measures: Means, Proportions, Correlations](../chapter-3/single-group-effect-sizes.md){ .md-button }

[Risk Ratios & Odds Ratios →](../chapter-3/risk-and-odds-ratios.md){ .md-button }

</div>
