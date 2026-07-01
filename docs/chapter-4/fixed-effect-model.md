---
summary: '<p>Every meta-analysis rests on a model — a story about how the effect sizes you observe were generated.</p><span class="toc-summary__sub">Key ideas</span><p class="toc-summary__chips">model · fixed-effect model · sampling error · you actually see · single true effect · trust the precise ones more</p><span class="toc-summary__sub">Key formulas</span><div class="toc-summary__math"><span class="arithmatex">\(\hat\theta_k = \theta + \epsilon_k\)</span><span class="arithmatex">\(\hat\theta = \frac{\sum_{k=1}^{K} \hat\theta_k w_k}{\sum_{k=1}^{K} w_k}\)</span></div>'
---
# The Fixed-Effect (Common-Effect) Model

> **Chapter 4 · Pooling Effect Sizes** · _AI-generated study companion to Harrer, Cuijpers, Furukawa & Ebert's *Doing Meta-Analysis with R* — not authoritative; trust the book._

<div class="ep-nav" markdown>

[← Common Problems: Data Formats & the Unit-of-Analysis Problem](../chapter-3/effect-size-data-problems.md){ .md-button }

[The Random-Effects Model →](../chapter-4/random-effects-model.md){ .md-button }

</div>

Every meta-analysis rests on a **model** — a story about how the effect sizes you observe were generated. The simplest story is the **fixed-effect model** (also called the *common-effect* or *equal-effects* model): it assumes that every study is really measuring the **same** single true effect, and that the only reason their results differ is **sampling error**. Get this model straight and the random-effects model (next lesson) is a one-line upgrade.

## The model

The fixed-effect model says a study $k$'s observed effect $\hat\theta_k$ is the one true effect $\theta$ plus that study's sampling error $\epsilon_k$:

$$\hat\theta_k = \theta + \epsilon_k$$

- $\hat\theta_k$ — the effect size **you actually see** in study $k$ (e.g. its Hedges' $g$).
- $\theta$ — the **single true effect**, shared by all studies. Note the missing subscript: there is no $\theta_k$, only one $\theta$. That is the whole assumption.
- $\epsilon_k$ — **sampling error**: study $k$ drew a finite sample, so it lands a bit above or below $\theta$ by chance.

What the formula is telling us: *observed effects scatter around one fixed truth, and the scatter is pure noise.* Because a bigger sample means a smaller standard error means a smaller $\epsilon_k$, precise studies sit closer to $\theta$ — so when we combine studies we should **trust the precise ones more**.

![Simulated studies with true effect θ = 0: effects with a small standard error cluster tightly around the truth, while dispersion widens as the standard error grows.](funnel1-1.png){ .slide }
_Relationship between effect size and standard error (simulation, true θ = 0) — Fig. 4.1, *Doing Meta-Analysis with R* (Harrer et al.)._
{ .slide-cap }

Read the picture top-to-bottom: near the top (small standard error) the points hug $\theta = 0$; lower down (large standard error) they fan out. That fanning is exactly $\epsilon_k$ growing — and exactly why low-SE studies deserve more weight.

We formalise "trust" as a **weight** $w_k$. Precision is the inverse of the variance $s_k^2$ (the squared standard error), so:

$$w_k = \frac{1}{s_k^2}$$

The pooled estimate $\hat\theta$ is then just the **weighted average** — multiply each effect by its weight, sum, and divide by the total weight:

$$\hat\theta = \frac{\sum_{k=1}^{K} \hat\theta_k w_k}{\sum_{k=1}^{K} w_k}$$

Because the weight is the inverse of the variance, this is called **inverse-variance weighting** (or *inverse-variance meta-analysis*) — the workhorse behind almost every pooled effect you will ever check.

!!! note "Simplify"
    Strip the symbols and it is one idea: **a weighted average where precise studies count more.** "Precise" = small standard error = large weight. A study with half the standard error of another has *four times* the weight (weight goes as $1/s^2$), so in a fixed-effect analysis a couple of large studies can dominate the result.

## Worked example

Take the book's `SuicidePrevention` data (9 studies, effect = Hedges' $g$, `se` = its standard error). Applying the three formulas by hand:

!!! example "Inverse-variance pooling by hand"
    1. Weight each study: $w_k = 1/\text{se}_k^2$. The most precise study (smallest `se`) gets the largest weight.
    2. Pooled effect: $\hat\theta = \dfrac{\sum w_k \hat\theta_k}{\sum w_k}$.

    The result is $g \approx -0.23$ — a small-to-moderate benefit of suicide-prevention programmes, assuming a fixed effect.

## In R

You rarely pool by hand — but doing it once shows there is no magic inside `metagen`. Here is the manual calculation on the pre-calculated effects (`es`) and standard errors (`se`):

```r
# SP_calc already holds Hedges' g ("es") and its standard error ("se")
# for the 9 SuicidePrevention studies.

SP_calc$w <- 1 / SP_calc$se^2                      # inverse-variance weight of each study
pooled_effect <- sum(SP_calc$w * SP_calc$es) /     # numerator: sum of weight * effect
                 sum(SP_calc$w)                    # denominator: sum of weights
pooled_effect
```
```text
## [1] -0.2311121
```

In practice you let the `{meta}` package do it — the same inverse-variance math runs when you pass `fixed = TRUE` (equivalently `common = TRUE` in newer `{meta}`) to any of its functions (`metagen`, `metacont`, `metabin`, …). The fixed-effect pooled effect is stored as `m$TE.fixed`.

!!! tip "▶ Verifying a meta-analysis"
    - **Was a fixed-effect model used at all?** In most fields it is the *wrong default*. It is only defensible when heterogeneity is genuinely absent **and** you have a strong reason to believe one common effect exists (e.g. exact replications, or subsets of one trial). If a review reports fixed-effect pooling for a mixed bag of real-world studies, challenge it — ask for the random-effects result (next lesson).
    - **Who is driving the estimate?** Because weights go as $1/s^2$, one or two large studies can supply most of the weight. Check the `%W` weight column: if a single study holds, say, 60% of the weight, the "meta-analysis" is largely that one study — note it.
    - **Is the standard error trustworthy?** The whole model hinges on $s_k^2$ being right. A mis-computed or mis-extracted SE silently distorts every weight. Spot-check a couple of studies' SEs against their reported CIs.
    - **Fixed vs random gap.** Always compare $\hat\theta_\text{fixed}$ with $\hat\theta_\text{random}$. A large gap is itself a red flag that heterogeneity matters and the fixed-effect number is misleading.

Next: the **random-effects model** — what changes when we admit the true effect is not one number but a distribution.


<div class="ep-nav" markdown>

[← Common Problems: Data Formats & the Unit-of-Analysis Problem](../chapter-3/effect-size-data-problems.md){ .md-button }

[The Random-Effects Model →](../chapter-4/random-effects-model.md){ .md-button }

</div>
