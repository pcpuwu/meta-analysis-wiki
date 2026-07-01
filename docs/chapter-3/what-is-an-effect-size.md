---
summary: '<p>Every row that ever enters your pipeline&#x27;s pooled estimate is, at bottom, two numbers: one that says how big the effect was and one that says how much to trust it.</p><span class="toc-summary__sub">Key ideas</span><p class="toc-summary__chips">two numbers · effect size · relationship between two entities · direction · magnitude · common</p><span class="toc-summary__sub">Key formulas</span><div class="toc-summary__math"><span class="arithmatex">\(\hat\theta_k = \theta_k + \epsilon_k\)</span><span class="arithmatex">\(SE = \frac{s}{\sqrt{n}}\)</span></div>'
---
# What Is an Effect Size?

> **Chapter 3 · Effect Sizes** · _AI-generated study companion to Harrer, Cuijpers, Furukawa & Ebert's *Doing Meta-Analysis with R* — not authoritative; trust the book._

<div class="ep-nav" markdown>

<span></span>

[Single-Group Measures: Means, Proportions, Correlations →](../chapter-3/single-group-effect-sizes.md){ .md-button }

</div>

Every row that ever enters your pipeline's pooled estimate is, at bottom, **two numbers**: one that says *how big the effect was* and one that says *how much to trust it*. The first is the **effect size**; the book defines it as a metric that quantifies the **relationship between two entities**, capturing both its **direction** and its **magnitude**. "Magnesium cut insomnia-severity scores by 0.3 standard deviations" is an effect size — direction (a reduction), magnitude (0.3 SD). Get this one concept straight and everything downstream (pooling, Egger's test, GRADE) is just arithmetic performed on effect sizes and their precisions.

Why can't you just average the raw numbers the papers report? Because different trials measure the same outcome in different ways — different insomnia scales, different units, sometimes only the proportion who "responded". So you must first convert each study to a **common** effect-size metric. The book asks that metric to satisfy four criteria, and every one is a place an audit can go wrong:

- **Comparable** — it means the same thing in every study (pooling point-differences from two different insomnia questionnaires is meaningless).
- **Computable** — you can actually derive its number from what each paper prints.
- **Reliable** — you can compute its **standard error**, so it can be pooled at all; the format must also suit the method without introducing bias.
- **Interpretable** — it is the right kind of metric to answer the question you asked.

## The formula

The book writes the true effect of study $k$ as $\theta_k$ (Greek *theta*) and the **observed** effect — the one printed in the paper — as $\hat\theta_k$, the hat marking it as an *estimate*. The two differ by **sampling error** $\epsilon_k$:

$$\hat\theta_k = \theta_k + \epsilon_k$$

- $\theta_k$ — the **true** effect size in study $k$'s population, which we never see.
- $\hat\theta_k$ — the effect we actually **observe**; an estimate of $\theta_k$.
- $\epsilon_k$ — **sampling error**: a study can only draw a finite sample from an effectively infinite population, so its estimate lands a bit off the truth by chance.

What the formula tells us: *the observed effect is the truth plus noise.* Studies with smaller $\epsilon$ estimate $\theta_k$ more **precisely**, and meta-analysis exploits exactly this — it gives precise studies more weight because they are better estimators.

But we can't see $\epsilon_k$ directly. We quantify it through the **standard error** ($SE$), defined as the standard deviation of the **sampling distribution** — the distribution of estimates you'd get if you re-drew a same-sized sample over and over. For a **mean**, statistical theory gives a formula that needs only the one sample you actually have:

$$SE = \frac{s}{\sqrt{n}}$$

- $s$ — the standard deviation of your sample.
- $n$ — the sample size.

The lever is $n$: larger samples shrink the $SE$, so the estimate is more precise. This $SE$ is the *second* number every effect size must carry — without it, no pooling.

## Worked example

The book builds the intuition by simulation: draw a sample from a population whose truth we *know* ($\mu = 10$, $\sigma = 2$), then check the formula against reality.

!!! example "The standard error, two ways"
    - Draw one sample of $n = 50$ and take its mean: $\bar{x} = 10.07$ — already close to the true 10.
    - Repeat the draw 1000 times and take the SD of those 1000 means (the *actual* sampling distribution): $SE = 0.267$.
    - Now apply the formula to the single sample: $s/\sqrt{50} = 0.262$.

    The formula (0.262) reproduces the brute-force simulation (0.267) almost exactly — from just one sample. That is the whole trick: we never re-run the world, we compute the $SE$ from the one study we have.

![Sample means drawn at sample sizes from 2 to 500: the estimates fan out widely for small n and funnel tightly toward the true mean of 10 as n grows.](simulse-1.png){ .slide }
_Sample mean and standard error as a function of sample size — Fig. 3.2, *Doing Meta-Analysis with R* (Harrer et al.)._
{ .slide-cap }

Read the funnel left-to-right: tiny samples scatter far from 10, large ones converge. The narrowing width *is* the shrinking $SE$ — and it is why a small supplement pilot deserves less weight than a large trial of the same question.

## In R

```r
# Set a seed so the "random" draw is reproducible
set.seed(123)
sample <- rnorm(n = 50, mean = 10, sd = 2)  # draw 50 obs from a known population

mean(sample)          # the sample mean
```
```text
## [1] 10.06881
```
```r
sd(sample) / sqrt(50) # SE of the mean = sample SD / sqrt(n)
```
```text
## [1] 0.2618756
```

`rnorm` simulates a "perfect world" where we know the population, purely to demonstrate the formula. In a real meta-analysis you never simulate — you read $\hat\theta_k$ and its $SE$ off each paper (or compute them from what it reports). Those two ingredients are all `{meta}`'s functions need.

!!! tip "▶ Verifying a meta-analysis"
    - **No standard error, no pooling.** If a study reports an effect but nothing from which an $SE$ can be derived (no CI, no SD, no $n$), it cannot legitimately be pooled — challenge its inclusion, or ask how the $SE$ was obtained.
    - **Was the $SE$ imputed?** When a pipeline back-fills a missing $SE$ (e.g. borrowing an SD from another study), that assumption drives the study's weight. Ask what was imputed and how sensitive the result is to it.
    - **Is the metric comparable?** If studies used different instruments but their effects were pooled as *raw* differences, the "same meaning across studies" criterion fails — a standardized metric was needed. Flag it.
    - **Precision sanity-check.** Weight tracks precision, so spot-check that a tiny trial isn't carrying a suspiciously small $SE$ (hence outsized weight) because of a mis-extracted SD or $n$.

Next: the simplest effect sizes — single-group **means, proportions, and correlations** — and the transforms that keep their standard errors honest.


<div class="ep-nav" markdown>

<span></span>

[Single-Group Measures: Means, Proportions, Correlations →](../chapter-3/single-group-effect-sizes.md){ .md-button }

</div>
