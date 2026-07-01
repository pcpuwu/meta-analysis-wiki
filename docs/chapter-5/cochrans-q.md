---
summary: '<p>Every heterogeneity statistic in this chapter is built on one quantity, so it pays to understand it directly: Cochran&#x27;s Q.</p><span class="toc-summary__sub">Key ideas</span><p class="toc-summary__chips">weighted sum of squares · under the fixed-effect model · residual · inverse-variance weight · twice · discourages</p><span class="toc-summary__sub">Key formula</span><div class="toc-summary__math"><span class="arithmatex">\(Q = \sum_{k=1}^{K} w_k\,(\hat\theta_k - \hat\theta)^2\)</span></div>'
---
# Cochran's Q

> **Chapter 5 · Between-Study Heterogeneity** · _AI-generated study companion to Harrer, Cuijpers, Furukawa & Ebert's *Doing Meta-Analysis with R* — not authoritative; trust the book._

<div class="ep-nav" markdown>

[← Why Between-Study Heterogeneity Matters](../chapter-5/why-heterogeneity-matters.md){ .md-button }

[Higgins & Thompson's I² and the H² Statistic →](../chapter-5/i-squared-and-h.md){ .md-button }

</div>

Every heterogeneity statistic in this chapter is built on one quantity, so it pays to understand it directly: **Cochran's $Q$**. $Q$ is the oldest way to ask "is there *more* scatter in these studies than sampling error alone can explain?" It is a **weighted sum of squares** — it adds up how far each study falls from the pooled effect, squares those gaps so they can't cancel, and weights each by the study's precision. $I^2$, $H^2$, and the DerSimonian–Laird $\tau^2$ estimator are all functions of $Q$, so a reviewer who understands $Q$ understands the machinery underneath all of them.

## The formula

$$Q = \sum_{k=1}^{K} w_k\,(\hat\theta_k - \hat\theta)^2$$

- $\hat\theta_k$ — the effect observed in study $k$.
- $\hat\theta$ — the pooled effect **under the fixed-effect model** (note: not the random-effects mean — that variant, $Q_\text{gen}$, appears in the $\tau^2$ lesson).
- $\hat\theta_k - \hat\theta$ — the **residual**: how far study $k$ sits from the average.
- $w_k = 1/s_k^2$ — the **inverse-variance weight**, the same precision weighting used to pool.

What the formula is telling us: $Q$ is total *weighted, squared deviation*. Because of the weight $w_k$, $Q$ does not depend on the raw size of the residuals alone — a *precise* study (small $s_k^2$, large $w_k$) that misses the pooled effect even slightly contributes a lot of $Q$, while an imprecise study can wander far and add little. So $Q$ mixes two things: how spread the studies are, **and** how precise they are.

The key statistical fact: **if the only source of scatter is sampling error** (no true between-study differences), $Q$ approximately follows a $\chi^2$ distribution with $K-1$ degrees of freedom. The mean of that distribution is $K-1$ itself. So $K-1$ is the amount of $Q$ you'd *expect* from chance alone — and $Q$ meaningfully above $K-1$ is your excess variation, the fingerprint of real heterogeneity.

!!! note "Simplify"
    Think of $K-1$ as the "chance budget." Roll $K$ studies that all share one true effect and $Q$ lands around $K-1$ on average. If your observed $Q$ is, say, 45 when $K-1 = 17$, the studies scattered far more than chance permits — the surplus (45 vs. 17) is between-study heterogeneity. That single comparison, $Q$ vs. $K-1$, is the seed of $I^2$ and $H^2$.

## Worked example — the book's simulation

The book simulates $K = 40$ studies ten thousand times, once with no heterogeneity (residuals $\sim \mathcal{N}(0,1)$) and once with added between-study variance (`rnorm(40) + rnorm(40)`), then computes $Q$ for each (weights set to 1 so they drop out):

```r
set.seed(123)
Q_fixed  <- replicate(10000, sum(rnorm(40)^2))               # no heterogeneity
Q_random <- replicate(10000, sum((rnorm(40) + rnorm(40))^2))  # + between-study variance
```

Plotting histograms of the two against a $\chi^2$ curve with $df = K-1 = 39$:

![Simulated Q under no heterogeneity follows the chi-squared(39) curve; with heterogeneity the Q values shift markedly to the right.](unnamed-chunk-127-3.png){ .slide }
_Distribution of simulated $Q$ with no heterogeneity — it tracks $\chi^2_{39}$ closely — Fig. 5.x, *Doing Meta-Analysis with R* (Harrer et al.)._
{ .slide-cap }

The no-heterogeneity $Q$ values hug the $\chi^2_{39}$ curve, centered near 39, exactly as theory predicts. The heterogeneous set is shifted right, its mean roughly **twice** as high — the excess is the extra variance the simulation injected. That rightward shift is the entire logic of the **$Q$-test of heterogeneity**: reject "no heterogeneity" when observed $Q$ is improbably large under $\chi^2_{K-1}$.

## Significance is not magnitude

Here the book is emphatic, and this is the reviewer's core lesson. The "$Q$-test" is even a misnomer — Cochran never intended $Q$ to be used as a significance test (Hoaglin 2016). Two structural flaws:

- **Underpowered with few studies.** With a handful of studies the $Q$-test rarely reaches significance *even when real heterogeneity exists*. A non-significant $Q$ from 5 studies is not evidence of homogeneity — it is evidence of nothing.
- **Over-powered with many studies (or large studies).** $Q$ grows both with $K$ **and** with study precision (sample size). Pool enough large studies and $Q$ turns significant on a heterogeneity so trivial it doesn't matter. Significance here reflects statistical *power*, not the *amount* of heterogeneity.

The book therefore explicitly **discourages** the common practice of choosing fixed- vs. random-effects based on whether the $Q$-test is significant. A $p$-value tells you *whether* there's excess scatter, never *how much* — and "how much" is what changes a decision.

!!! tip "▶ Verifying a meta-analysis"
    - **Model chosen by the $Q$-test → challenge.** "Q was non-significant, so we used fixed-effect" is exactly the discouraged move — especially with few studies, where $Q$ is underpowered. Random-effects should be the default regardless.
    - **"$Q$ non-significant → no heterogeneity" from small $k$ → reject the inference.** Underpowered. Ask for $I^2$ *with its CI* and the prediction interval before believing homogeneity.
    - **"$Q$ significant → serious heterogeneity" from many/large studies → downgrade.** With high power, significance can attach to negligible heterogeneity. Ask for the *magnitude* ($\tau$, prediction interval), not the $p$-value.
    - **Only a $Q$ $p$-value reported → insufficient.** $Q$ alone is never an adequate heterogeneity report; it must be paired with a magnitude measure.

Next: **$I^2$ and $H^2$** — how the book rescales $Q$ into a proportion that (partly) sidesteps its dependence on study count.


<div class="ep-nav" markdown>

[← Why Between-Study Heterogeneity Matters](../chapter-5/why-heterogeneity-matters.md){ .md-button }

[Higgins & Thompson's I² and the H² Statistic →](../chapter-5/i-squared-and-h.md){ .md-button }

</div>
