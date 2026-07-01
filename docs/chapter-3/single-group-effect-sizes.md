---
summary: '<p>Not every meta-analysis compares a treatment to a control. Sometimes each study contributes a one-variable summary — the average value of something, the fraction of pe…</p><span class="toc-summary__sub">Key ideas</span><p class="toc-summary__chips">one-variable · observational designs · transform · Means · Proportions · artificially compresses</p><span class="toc-summary__sub">Key formulas</span><div class="toc-summary__math"><span class="arithmatex">\(p_{\text{logit}} = \log_{e}\!\left(\frac{p}{1-p}\right) \qquad SE_{p_{\text{logit}}} = \sqrt{\frac{1}{np}+\frac{1}{n(1-p)}}\)</span><span class="arithmatex">\(r_{xy} = \frac{\sigma^{2}_{xy}}{\sigma_x \sigma_y} \qquad SE_{r_{xy}} = \frac{1-r_{xy}^2}{\sqrt{n-2}}\)</span></div>'
---
# Single-Group Measures: Means, Proportions, Correlations

> **Chapter 3 · Effect Sizes** · _AI-generated study companion to Harrer, Cuijpers, Furukawa & Ebert's *Doing Meta-Analysis with R* — not authoritative; trust the book._

<div class="ep-nav" markdown>

[← What Is an Effect Size?](../chapter-3/what-is-an-effect-size.md){ .md-button }

[(Standardized) Mean Differences →](../chapter-3/mean-differences.md){ .md-button }

</div>

Not every meta-analysis compares a treatment to a control. Sometimes each study contributes a **one-variable** summary — the average value of something, the fraction of people with a condition, or how strongly two things move together. These are the effect sizes of **observational designs**, and they show up in your pipeline whenever a supplement question is framed as "what is the typical serum level?", "what share of users report side-effects?", or "how well does intake correlate with the outcome?". Each has a clean effect-size formula *and* a standard-error formula — but two of the three need a **transform** before pooling, and skipping that transform is a common, silent error.

## The formula

**Means.** The arithmetic mean and its standard error:

$$\bar{x} = \frac{\sum_{i=1}^{n} x_i}{n} \qquad SE_{\bar{x}} = \frac{s}{\sqrt{n}}$$

$\bar{x}$ is the average of the $n$ values $x_i$; $s$ is the sample SD. Nothing exotic — the mean's sampling distribution is already roughly normal, so no transform is needed. Prepare columns **`n`**, **`mean`**, **`sd`**.

**Proportions.** A proportion is the share of a sample in some category — prevalence, response rate, event rate:

$$p = \frac{k}{n} \qquad SE_{p} = \sqrt{\frac{p(1-p)}{n}}$$

$k$ is the count in the category, $n$ the sample size. The catch: $p$ is trapped in $[0,1]$. When $p$ sits near 0 or 1, its sampling distribution is skewed (a sample proportion *can't* fall outside the range), and the $SE$ formula **artificially compresses** — you overestimate the precision. The fix is to **logit-transform** before pooling: convert $p$ to log-odds, where $p = 0.5$ maps to 0 and there is no ceiling or floor.

$$p_{\text{logit}} = \log_{e}\!\left(\frac{p}{1-p}\right) \qquad SE_{p_{\text{logit}}} = \sqrt{\frac{1}{np}+\frac{1}{n(1-p)}}$$

The natural log $\log_e$ pulls the distribution back toward normality so the $SE$ is honest. The `{meta}` function does this automatically — you only supply **`event`** ($k$) and **`n`**.

**Correlations.** A Pearson product-moment correlation measures co-variation between two continuous variables:

$$r_{xy} = \frac{\sigma^{2}_{xy}}{\sigma_x \sigma_y} \qquad SE_{r_{xy}} = \frac{1-r_{xy}^2}{\sqrt{n-2}}$$

$\sigma^{2}_{xy}$ is the covariance of $x$ and $y$; $\sigma_x,\sigma_y$ their SDs; $r$ ranges $-1$ to $1$. Cohen's rough conventions: $r\approx0.10$ small, $0.30$ moderate, $0.50$ large. Like proportions, $r$ is range-restricted, so its $SE$ is biased at small $n$. The standard remedy is **Fisher's $z$**:

$$z = 0.5\log_{e}\!\left(\frac{1+r}{1-r}\right) \qquad SE_{z} = \frac{1}{\sqrt{n-3}}$$

Again a log transform buys approximate normality; note $SE_z$ depends **only on $n$**. Supply **`cor`** and **`n`**; the function Fisher-transforms for you.

!!! note "Simplify"
    Two of these three metrics live inside a fixed range, and near the edges of that range a naive $SE$ lies to you — it says the estimate is more precise than it is. The **logit** (for proportions) and **Fisher's $z$** (for correlations) are the same idea: run the number through a natural log so the sampling distribution becomes bell-shaped and the $SE$ behaves. You rarely apply them by hand — but you must confirm they *were* applied.

## Worked example

!!! example "A proportion and a correlation by hand"
    - **Proportion:** $k = 25$ events in $n = 125$ people gives $p = 25/125 = 0.2$, and $SE_p = \sqrt{0.2 \times 0.8 / 125} = 0.036$.
    - **Correlation:** two simulated variables give $r = 0.284$; Fisher's $z = 0.5\log_e\!\big((1+0.284)/(1-0.284)\big) = 0.292$. Here $r$ and $z$ are close because $r$ is modest — the gap widens as $r$ approaches $\pm 1$.

## In R

```r
# --- Proportion ---
k <- 25; n <- 125
p <- k / n                 # 0.20
sqrt((p * (1 - p)) / n)    # SE of the proportion
```
```text
## [1] 0.03577709
```
```r
# --- Correlation + Fisher's z ---
set.seed(12345)
x <- rnorm(20, 50, 10); y <- rnorm(20, 10, 3)
r <- cor(x, y)             # Pearson r
z <- 0.5 * log((1 + r) / (1 - r))   # Fisher's z transform
c(r = r, z = z)
```
```text
## [1] r 0.2840509   z 0.2920831
```

These snippets show the raw quantities; in a real pool you pass `event`/`n` (proportions) or `cor`/`n` (correlations) to `{meta}` and the transform happens under the hood. (A related case — one continuous, one binary variable — gives a **point-biserial correlation**, which the book recommends *converting to an SMD* rather than pooling directly.)

!!! tip "▶ Verifying a meta-analysis"
    - **Proportions near 0 or 1 without a logit transform.** Rare-adverse-event rates or near-universal-response rates pooled on the raw scale will show **too-tight** confidence intervals — challenge and ask for the logit-based pool.
    - **Correlations pooled raw, especially at small $n$.** If effects were combined without Fisher's $z$, the $SE$s are biased; ask whether the analysis used `sm = "ZCOR"` (or equivalent). CIs on Fisher's $z$ back-transform to *asymmetric* CIs on $r$ — symmetric CIs on $r$ are a tell that no transform ran.
    - **Means pooled across instruments.** Averaging raw means from different scales fails the *comparable* criterion — that is an SMD situation, not a raw-mean one.
    - **Point-biserial correlations pooled as-is.** With unequal group sizes they are range-restricted; expect a conversion to SMD instead.

Next: the workhorse of intervention meta-analysis — **(standardized) mean differences** between a treatment and control group.


<div class="ep-nav" markdown>

[← What Is an Effect Size?](../chapter-3/what-is-an-effect-size.md){ .md-button }

[(Standardized) Mean Differences →](../chapter-3/mean-differences.md){ .md-button }

</div>
