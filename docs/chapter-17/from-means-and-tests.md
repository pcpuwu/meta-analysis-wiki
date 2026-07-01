---
summary: '<p>A meta-analysis needs every study on the same effect-size scale with its standard error — that is the raw material metagen pools.</p><span class="toc-summary__sub">Key ideas</span><p class="toc-summary__chips">same effect-size scale · standard error · conversion · Mean + standard error → SMD · Point-biserial correlation ↔ SMD · point-biserial</p><span class="toc-summary__sub">Key formulas</span><div class="toc-summary__math"><span class="arithmatex">\(r_{pb} = \frac{\text{SMD}}{\sqrt{\text{SMD}^2+4}} \qquad\qquad \text{SMD}=\frac{2\,r_{pb}}{\sqrt{1-r_{pb}^2}}\)</span><span class="arithmatex">\(r_{pb} = \frac{\text{SMD}}{\sqrt{\text{SMD}^2+\dfrac{N^2-2N}{n_1 n_2}}} \qquad\qquad \text{SMD} = \frac{r_{pb}}{\sqrt{(1-r^2)\left(\frac{n_1}{N}\left(1-\frac{n_1}{N}\right)\right)}}\)</span></div>'
---
# From Means, Regression Coefficients, Correlations, ANOVA & t-Tests

> **Chapter 17 · Effect Size Calculation & Conversion** · _AI-generated study companion to Harrer, Cuijpers, Furukawa & Ebert's *Doing Meta-Analysis with R* — not authoritative; trust the book._

<div class="ep-nav" markdown>

[← Traffic-Light Plots](../chapter-15/traffic-light-plots.md){ .md-button }

[From p-Values and χ² Tests →](../chapter-17/from-p-values-and-chi-square.md){ .md-button }

</div>

A meta-analysis needs every study on the **same effect-size scale** with its **standard error** — that is the raw material `metagen` pools. But primary studies almost never cooperate. One supplement RCT reports group means and standard *errors*; an older one reports only a two-sample $t$; a third buries the effect inside a one-way ANOVA $F$; a fourth gives a correlation between "took the supplement (yes/no)" and the outcome. Throwing those studies away shrinks your evidence base and can bias it (the studies with awkward reporting are often the older, smaller ones). The alternative is **conversion**: turn whatever a study *did* report into a standardized mean difference (**SMD** / Cohen's $d$) or **Hedges' $g$**, plus its SE, then feed the pre-calculated effect into `metagen`. The book's **{esc}** package (Lüdecke) does each conversion with one function call, and every function prints the effect size *and* its standard error — both of which you need.

For an auditor this is a silent-corruption hotspot: a conversion fed the wrong input (SD where SE was expected, unequal groups treated as equal) produces a number that looks reasonable and quietly poisons the pool. So learn which formula each conversion uses and what it demands.

## The formulas

**Mean + standard error → SMD.** If a study gives you a mean and its **standard error** (not SD), recover the SD first, using the definition that a mean's SE is its SD with the sample size factored out:

$$\text{SD} = \text{SE}\sqrt{n}$$

- $\text{SE}$ — the reported standard error of the group mean; $n$ — that group's sample size; $\text{SD}$ — the recovered standard deviation. *Use when:* means and SEs are reported per group. Once you have both groups' SDs you are back to an ordinary SMD. `esc_mean_se` does the whole chain.

**Point-biserial correlation ↔ SMD.** A correlation between a binary group indicator and a continuous outcome is a **point-biserial** $r_{pb}$, and for **equally sized** groups it maps to an SMD by:

$$r_{pb} = \frac{\text{SMD}}{\sqrt{\text{SMD}^2+4}} \qquad\qquad \text{SMD}=\frac{2\,r_{pb}}{\sqrt{1-r_{pb}^2}}$$

- $r_{pb}$ — point-biserial correlation; $\text{SMD}$ — the standardized mean difference it implies. *Use when:* $n_1 = n_2$. The "$4$" is exactly what assumes balanced arms.

For **unequally sized** groups you must switch formulas (using this one on unbalanced arms is a real error source):

$$r_{pb} = \frac{\text{SMD}}{\sqrt{\text{SMD}^2+\dfrac{N^2-2N}{n_1 n_2}}} \qquad\qquad \text{SMD} = \frac{r_{pb}}{\sqrt{(1-r^2)\left(\frac{n_1}{N}\left(1-\frac{n_1}{N}\right)\right)}}$$

- $n_1, n_2$ — the two group sizes; $N = n_1+n_2$ — total. *Use when:* arms are unbalanced. `esc_rpb` handles it once you pass both group sizes.

**One-way ANOVA $F$ → SMD.** For a one-way ANOVA with **exactly two groups** (identifiable because its degrees of freedom start with 1, e.g. $F_{1,147}$):

$$\text{SMD} = \sqrt{ F\left(\frac{n_1+n_2}{n_1 n_2}\right)\left(\frac{n_1+n_2}{n_1+n_2-2}\right)}$$

- $F$ — the reported $F$-value; $n_1, n_2$ — group sizes. *Use when:* the ANOVA compares two arms only — the square root loses the sign, so you must restore direction yourself.

**Two-sample $t$ → SMD.** For an **independent** two-sample $t$-test:

$$\text{SMD} = \frac{t(n_1+n_2)}{\sqrt{(n_1+n_2-2)(n_1 n_2)}}$$

- $t$ — the $t$-statistic (keep its sign); $n_1, n_2$ — group sizes. *Use when:* only a $t$ and the group sizes are reported.

**Regression coefficients.** The book converts a regression coefficient to $d$, $g$, or $r$ with `esc_B` (unstandardized $b$) and `esc_beta` (standardized $\beta$), citing Lipsey & Wilson's Appendix B for the underlying algebra rather than printing a formula — so I won't reproduce one here. The load-bearing caveat is that a coefficient is only comparable across studies if the **same model** was fit; coefficients pulled from multiple-regression models that controlled for *different* covariates are not on a common scale.

## Worked example

!!! example "Mean + SE → d"
    A trial reports group 1: mean $8.5$, SE $1.5$, $n=50$; group 2: mean $11$, SE $1.8$, $n=60$. `esc_mean_se(..., es.type = "d")` first turns each SE back into an SD via $\text{SD}=\text{SE}\sqrt{n}$, then forms the SMD: $d = -0.2012$ with SE $= 0.1920$. The sign is negative because group 1's mean is lower — direction is preserved from the means, which is exactly why mean-based conversions are safer than $F$-based ones.

## In R

```r
library(esc)

# 17.1  mean + standard error -> SMD (es.type = "g" for Hedges' g)
esc_mean_se(grp1m = 8.5, grp1se = 1.5, grp1n = 50,   # group 1 mean, SE, n
            grp2m = 11,  grp2se = 1.8, grp2n = 60,   # group 2 mean, SE, n
            es.type = "d")                           # "d" = SMD, "g" = Hedges' g

# 17.4  one-way ANOVA F (two groups) -> Hedges' g
esc_f(f = 5.04, grp1n = 519, grp2n = 528, es.type = "g")

# 17.5  independent two-sample t -> SMD
esc_t(t = 3.3, grp1n = 100, grp2n = 150, es.type = "d")

# 17.3  point-biserial correlation -> SMD (handles unequal n internally)
esc_rpb(r = 0.25, grp1n = 99, grp2n = 120, es.type = "d")

# 17.2  standardized regression coefficient -> correlation r
esc_beta(beta = 0.32, sdy = 5, grp1n = 100, grp2n = 150, es.type = "r")
```

```text
##      Conversion: mean and se to effect size d
##     Effect Size:  -0.2012
##  Standard Error:   0.1920
```

Every `esc_*` call prints the same block: the converted **Effect Size**, its **Standard Error**, variance, CI, and an inverse-variance **Weight**. The two you carry into `metagen` are Effect Size and Standard Error. The `es.type` switch is not cosmetic — `"d"` gives an SMD, `"g"` applies Hedges' small-sample correction, and mixing the two across studies in one pool is a scale inconsistency.

!!! tip "▶ Verifying a meta-analysis"
    - **SD vs SE mix-up.** The single most common extraction error. If a converted effect's SE looks implausibly tiny, check whether the source reported a *standard error* that was fed in as a *standard deviation* (or vice-versa) — $\text{SD}=\text{SE}\sqrt{n}$ means the two differ by a factor of $\sqrt{n}$, so the mistake inflates or deflates weight enormously.
    - **Equal-vs-unequal-groups formula.** A point-biserial conversion done with the balanced-arm formula on a lopsided supplement trial (say 30 vs 120) is wrong. Confirm the unequal-groups path (both `grp1n` and `grp2n`) was used whenever arms differ.
    - **Sign lost in $F$-conversions.** $F$ and $\chi^2$ are unsigned; the square-root formula cannot tell "supplement better" from "placebo better." Any effect recovered from an ANOVA $F$ must have its direction restored from the reported means — spot-check that the sign matches the narrative.
    - **$d$/$g$ consistency.** Confirm every converted study used the same `es.type`; a pool that silently blends Cohen's $d$ and Hedges' $g$ is on subtly different scales.
    - **Regression coefficients across different models.** If some studies contributed a $b$ from a covariate-adjusted regression and others a crude mean difference, challenge the pool — the adjusted effects answer a different question.

Next: recovering an effect and its SE when a study reports only a **$p$-value** or a **$\chi^2$** — the shakiest conversions of all.


<div class="ep-nav" markdown>

[← Traffic-Light Plots](../chapter-15/traffic-light-plots.md){ .md-button }

[From p-Values and χ² Tests →](../chapter-17/from-p-values-and-chi-square.md){ .md-button }

</div>
