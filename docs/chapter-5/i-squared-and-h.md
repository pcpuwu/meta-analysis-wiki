---
summary: '<p>Cochran&#x27;s Q has an awkward property for reporting: its raw value depends on the number of studies, so a Q of 45 means something different in a 5-study analysis than in…</p><span class="toc-summary__sub">Key ideas</span><p class="toc-summary__chips">excess · moderate · substantial · with a confidence interval</p><span class="toc-summary__sub">Key formulas</span><div class="toc-summary__math"><span class="arithmatex">\(I^2 = \frac{Q - (K-1)}{Q}\)</span><span class="arithmatex">\(H^2 = \frac{Q}{K-1}\)</span></div>'
---
# Higgins & Thompson's I² and the H² Statistic

> **Chapter 5 · Between-Study Heterogeneity** · _AI-generated study companion to Harrer, Cuijpers, Furukawa & Ebert's *Doing Meta-Analysis with R* — not authoritative; trust the book._

<div class="ep-nav" markdown>

[← Cochran's Q](../chapter-5/cochrans-q.md){ .md-button }

[Heterogeneity Variance τ² and Which Measure to Use →](../chapter-5/tau-squared.md){ .md-button }

</div>

Cochran's $Q$ has an awkward property for reporting: its raw value depends on the number of studies, so a $Q$ of 45 means something different in a 5-study analysis than in a 50-study one. **Higgins & Thompson's $I^2$** fixes the presentation by rescaling $Q$ into a *percentage* — "what fraction of the observed variation is real heterogeneity rather than sampling error?" That single, unit-free number, plus its famous 25/50/75 rule of thumb, is why $I^2$ is the heterogeneity statistic you'll see quoted in almost every abstract. It is also the most *misread* one, so this lesson is as much about its limits as its formula.

## The formula

$I^2$ takes the excess of $Q$ over its chance expectation $K-1$ and expresses it as a share of $Q$:

$$I^2 = \frac{Q - (K-1)}{Q}$$

- $Q$ — Cochran's $Q$ (total weighted, squared scatter).
- $K-1$ — degrees of freedom = the $Q$ you'd expect from sampling error alone.
- $Q - (K-1)$ — the **excess** variation attributed to true between-study differences.

What the formula is telling us: of the total scatter $Q$, the piece above the chance budget $K-1$ is heterogeneity; $I^2$ reports that piece as a proportion. Because $I^2$ cannot be negative, the convention is: if $Q < K-1$ (less scatter than chance predicts), set $I^2 = 0$ rather than report a negative number.

The **$H^2$ statistic** is the same raw material as a *ratio* instead of a *share*:

$$H^2 = \frac{Q}{K-1}$$

Observed variation over expected variation. $H^2 = 1$ means $Q$ sits exactly at its chance expectation — no heterogeneity; $H^2 > 1$ signals heterogeneity. $H^2$ is cleaner than $I^2$ in one respect: it needs no artificial flooring, because a ratio below 1 is simply "no heterogeneity" and doesn't have to be clipped. (`{meta}` prints $H$, the square root, by default.) In practice $H^2$ is far less commonly reported, but it carries the same information.

!!! note "Simplify"
    Both are just $Q$ vs. $K-1$ dressed differently. $H^2$ = "how many times bigger is the scatter than chance?" $I^2$ = "what percent of the scatter is *not* chance?" With $Q = 45$ and $K-1 = 17$: $H^2 = 45/17 \approx 2.6$, and $I^2 = (45-17)/45 \approx 62\%$.

## Worked example — reusing the Q simulation

The book computes $I^2$ from single draws of its $Q$ simulation ($K = 40$, so $K-1 = 39$):

```r
k <- 40
Q_fixed[10]                       # a no-heterogeneity draw
## [1] 35.85787
(Q_fixed[10] - (k - 1)) / Q_fixed[10]
## [1] -0.08762746                # negative -> floored to I^2 = 0%
```

Here $Q = 35.9$ is *below* the chance budget of 39, so the formula returns a negative number; we report $I^2 = 0\%$ — correct, since this draw had no heterogeneity built in. For a draw from the heterogeneous simulation:

```r
(Q_random[10] - (k - 1)) / Q_random[10]
## [1] 0.5692061                  # I^2 ~ 50%
```

$I^2 \approx 57\%$ — about half the variation is between-study, matching the simulation, which mixed sampling error and true variance in equal parts.

## The 25 / 50 / 75 bands — and why they lie a little

Higgins & Thompson's rule of thumb:

- $I^2 = 25\%$ — **low** heterogeneity
- $I^2 = 50\%$ — **moderate** heterogeneity
- $I^2 = 75\%$ — **substantial** heterogeneity

Convenient, and everyone knows them — which is exactly the danger. The book stresses two things the bands obscure:

1. **$I^2$ is not an absolute amount of heterogeneity.** It is a *proportion* of the variation, not a quantity in the effect-size metric. An $I^2$ of 70% tells you heterogeneity dominates the scatter; it says *nothing* about whether the true effects span a clinically trivial range or an enormous one. Only $\tau$ (next lesson) speaks in the effect metric.
2. **$I^2$ still depends on study precision.** As studies get larger, sampling error $\epsilon \to 0$, so the *chance* share of variation shrinks and $I^2$ drifts toward 100% — purely because the studies are big, not because the true effects diverged more. Two meta-analyses with *identical* true-effect spread can post very different $I^2$ if their studies differ in size. $H^2$ inherits the same flaw.

So $I^2$ answers "what fraction is heterogeneity?" but neither "how much heterogeneity, in real units?" nor "is that fraction estimated precisely?" — which is why the book insists it be reported **with a confidence interval** and never relied on alone.

!!! tip "▶ Verifying a meta-analysis"
    - **$I^2$ with no confidence interval → incomplete.** With few studies the CI is enormous; a bare "$I^2 = 40\%$" can be compatible with anything from 0% to 80%. Demand the interval.
    - **$I^2$ read as an *amount* of heterogeneity → challenge.** "$I^2 = 80\%$, so effects vary hugely" is wrong — it's a proportion. Ask for $\tau$ and the prediction interval to see the spread in real units.
    - **Low $I^2$ from many large studies → don't over-trust; high $I^2$ likewise inflated.** Remember $I^2$ rises with precision. A big-trial analysis can show high $I^2$ on a trivial true spread. Cross-check against $\tau$.
    - **$I^2 = 0\%$ from small $k$ → suspicious.** Often the floored-negative artifact you saw above, not genuine homogeneity. Look at the CI and $\tau^2$ before concluding "no heterogeneity."

Next: **$\tau^2$ and $\tau$** — the one measure that speaks in the effect-size metric, and the book's advice on which measure to actually report.


<div class="ep-nav" markdown>

[← Cochran's Q](../chapter-5/cochrans-q.md){ .md-button }

[Heterogeneity Variance τ² and Which Measure to Use →](../chapter-5/tau-squared.md){ .md-button }

</div>
