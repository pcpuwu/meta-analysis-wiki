---
summary: '<p>The usual pitch for meta-analysis is that it buys you power: several imprecise studies pool into one precise estimate, so an effect too small for any single trial to c…</p><span class="toc-summary__sub">Key ideas</span><p class="toc-summary__chips">underpowered · Power analysis · Power · Type II error · 80% power · moderate</p><span class="toc-summary__sub">Key formulas</span><div class="toc-summary__math"><span class="arithmatex">\(\sigma_{\theta}=\sqrt{\dfrac{\left(\dfrac{n_1+n_2}{n_1 n_2}\right)+\left(\dfrac{\theta^2}{2(n_1+n_2)}\right)}{K}}\)</span><span class="arithmatex">\(\sigma^{*}_{\theta}=\sqrt{\dfrac{\left(\dfrac{n_1+n_2}{n_1 n_2}\right)+\left(\dfrac{\theta^2}{2(n_1+n_2)}\right)+\tau^2}{K}}\)</span></div>'
---
# Power in Meta-Analysis: Fixed & Random Effects

> **Chapter 14 · Power Analysis** · _AI-generated study companion to Harrer, Cuijpers, Furukawa & Ebert's *Doing Meta-Analysis with R* — not authoritative; trust the book._

<div class="ep-nav" markdown>

[← Subgroup Analyses in Three-Level Models](../chapter-10/subgroups-in-three-level-models.md){ .md-button }

[Power for Subgroup Analyses →](../chapter-14/power-for-subgroups.md){ .md-button }

</div>

The usual pitch for meta-analysis is that it *buys* you power: several imprecise studies pool into one precise estimate, so an effect too small for any single trial to confirm can finally clear the significance bar. Often true — but not automatic. Many meta-analyses pool only a handful of studies (the median Cochrane review has **six**), and when the true effect is small or the studies disagree, the pooled result can still be **underpowered** — unable to detect a real effect even though one exists. For an auditor, that is the crux: a non-significant pooled effect might mean "the treatment does nothing," or it might mean "we never had the power to tell." **Power analysis** distinguishes the two.

**Power** is the probability that a test detects an effect *given that the effect is real* — the complement of the **Type II error** rate $\beta$ (a false negative, missing a true effect):

$$\text{Power} = P(\text{reject } H_0 \mid \mu_1 \neq \mu_2) = 1 - \beta$$

- $\mu_1 \neq \mu_2$ — the alternative hypothesis: the two groups really do differ (an effect exists).
- $\beta$ — the chance you *fail* to reject the null even though the effect is real.
- By convention $\alpha$ (the false-positive rate) is fixed at 0.05 and $\beta$ at 0.20, giving the familiar **80% power** threshold. Below it, a "no effect" finding is not trustworthy.

Power is not read off after the fact — it depends on the *assumed* true effect. To ask "did this meta-analysis have enough power?" you must name a specific effect worth detecting (e.g. SMD = 0.24, the threshold Cuijpers found still meaningful to depression patients).

## The formula — fixed-effect case

Detection hinges on the $z$-score: the pooled effect over its standard error must reach 1.96 to be significant at $p < 0.05$:

$$z = \frac{\theta}{\sigma_{\theta}} \qquad \text{where} \quad |z| \geq 1.96$$

- $\theta$ — the assumed true effect (a standardized mean difference).
- $\sigma_{\theta}$ — the standard error of the *pooled* effect.

The pooled standard error under a fixed-effect model, assuming equal group sizes across studies:

$$\sigma_{\theta}=\sqrt{\dfrac{\left(\dfrac{n_1+n_2}{n_1 n_2}\right)+\left(\dfrac{\theta^2}{2(n_1+n_2)}\right)}{K}}$$

- $n_1, n_2$ — participants in each arm of a study.
- $K$ — the number of studies pooled.
- The whole numerator is (roughly) a single study's variance; dividing by $K$ is the payoff of meta-analysis — pooling multiplies precision $K$-fold, so $\sigma_{\theta}$ shrinks as $\sqrt{K}$ grows.

Feed $z$ into the normal CDF to get power:

$$\text{Power} = 1 - \Phi(1.96 - z) + \Phi(-1.96 - z)$$

- $\Phi$ — the cumulative distribution function of the standard normal (`pnorm` in R); it converts a $z$-value into a probability.
- $1.96$ — the critical value $c_\alpha$ at $\alpha = 0.05$.

## The random-effects case — heterogeneity erodes power

Real studies disagree, and that disagreement — the between-study variance $\tau^2$ — adds straight into the pooled standard error:

$$\sigma^{*}_{\theta}=\sqrt{\dfrac{\left(\dfrac{n_1+n_2}{n_1 n_2}\right)+\left(\dfrac{\theta^2}{2(n_1+n_2)}\right)+\tau^2}{K}}$$

The lone new term is $\tau^2$ in the numerator. It inflates $\sigma^{*}_{\theta}$, which *shrinks* $z$ and *lowers* power. Heterogeneity is not just an interpretation nuisance — it is a direct tax on your ability to detect anything.

!!! note "Simplify"
    You almost never know $\tau^2$ before seeing the data, so power planning uses Hedges & Pigott's rule-of-thumb multipliers on the fixed-effect variance $\sigma_{\theta}^2$: **low** heterogeneity $\approx \sqrt{1.33 \times \sigma_{\theta}^2/K}$, **moderate** $\approx \sqrt{1.67 \times \sigma_{\theta}^2/K}$, **high** $\approx \sqrt{2 \times \sigma_{\theta}^2/K}$. Read them as "high heterogeneity roughly *doubles* the pooled variance" — i.e. it can halve your effective sample. The more the studies scatter, the more of them you need to reach the same power.

## Worked example

!!! example "10 studies, 25 per arm, hunting SMD = 0.2"
    With $K = 10$ studies of 25-per-arm and a target effect of $\theta = 0.2$, the fixed-effect calculation returns **60.6% power** — underpowered *despite* ten studies. Switch to a moderate-heterogeneity random-effects assumption and the same design drops to **40.8%**. The 20-point fall is $\tau^2$ doing its damage: the between-study noise widens the pooled interval and washes out the small effect.

## In R

The arithmetic, done by hand first so there is no mystery inside the helper:

```r
# Define assumptions
theta <- 0.2      # effect size we want to detect (SMD)
K     <- 10       # number of studies
n1    <- 25       # per-arm sample size, group 1
n2    <- 25       # per-arm sample size, group 2

# Pooled standard error under the fixed-effect model (formula 14.3)
sigma <- sqrt(((n1+n2)/(n1*n2)+(theta^2/(2*n1+n2)))/K)

z <- theta/sigma                          # pooled effect / its SE
1 - pnorm(1.96-z) + pnorm(-1.96-z)        # power via the normal CDF
```
```text
## [1] 0.6059151
```

The `power.analysis` function in `{dmetar}` wraps all of this and draws the curve:

```r
library(dmetar)
power.analysis(d = 0.2,   # plausible true effect (SMD)
               k = 10,    # expected number of studies
               n1 = 25,
               n2 = 25,
               p = 0.05,             # alpha level
               heterogeneity = "moderate")  # "fixed", "low", "moderate", "high"
```
```text
## Random-effects model used (moderate heterogeneity assumed).
## Power: 40.76%
```

Set `heterogeneity = "fixed"` (the default) and you recover the 60.66% fixed-effect figure. Its plot places your design as a red dot on a power curve running from SMD 0 to 1:

![Fixed-effect power curve: power rises with the true effect size; the red dot marks a design with 60.6% power to detect SMD = 0.2, below the 80% dashed line.](unnamed-chunk-464-1.png){ .slide }
_Power as a function of assumed effect size, `power.analysis(d = 0.2, k = 10, n1 = n2 = 25)` — Fig. 14.x, *Doing Meta-Analysis with R* (Harrer et al.)._
{ .slide-cap }

The family of curves below makes the three levers visible at once. Each colour band is one true effect $\theta$; within a band, darker lines are higher heterogeneity. Read where a curve crosses the 80% line to see how many studies that scenario demands.

![Power of random-effects meta-analyses (n = 50 per study). Green = θ 0.3, red = θ 0.2, blue = θ 0.1; darker shades are higher between-study heterogeneity.](power-1.png){ .slide }
_Power vs. number of studies, by true effect and heterogeneity — Fig. 14.1, *Doing Meta-Analysis with R* (Harrer et al.)._
{ .slide-cap }

The blue $\theta = 0.1$ band never reaches 80% even at 50 studies — a genuinely tiny effect can be *practically undetectable*. The green $\theta = 0.3$ band clears 80% by roughly 10 studies, though heterogeneity (darker greens) still pushes that number up.

!!! tip "▶ Verifying a meta-analysis"
    - **A non-significant pooled effect read as "no effect."** The headline red flag. Before accepting a null, run `power.analysis` with the smallest clinically meaningful effect (for a supplement, the outcome's MCID): if power is well under 80%, the study was *inconclusive*, not negative — challenge any "supplement X doesn't work" claim built on it.
    - **Post-hoc power quoted to defend a null.** Power computed *after* the fact from the observed effect is circular — just a re-expression of the $p$-value (the "abuse of power"). Discount it; demand an *a priori*, MCID-based calculation.
    - **Heterogeneity ignored in the power story.** A power claim built on a fixed-effect assumption while $I^2$ is high is optimistic — real $\tau^2$ can cut power by a third (60.6% → 40.8% here). For a heterogeneous pool, insist on the random-effects figure.
    - **Small $K$ oversold.** "We pooled 8 RCTs" sounds decisive, but for a small effect 8 studies can sit far below 80%. Ask what effect the pool could actually detect at 80% — if it exceeds the effect claimed, the analysis was never able to see it.

Next: the same logic sharpened for **subgroup analyses** — where detecting a *difference between* groups needs far more studies than detecting an overall effect.


<div class="ep-nav" markdown>

[← Subgroup Analyses in Three-Level Models](../chapter-10/subgroups-in-three-level-models.md){ .md-button }

[Power for Subgroup Analyses →](../chapter-14/power-for-subgroups.md){ .md-button }

</div>
