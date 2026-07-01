---
summary: '<p>Q tells you whether there&#x27;s excess scatter; I^2 tells you what fraction of the scatter is heterogeneity.</p><span class="toc-summary__sub">Key ideas</span><p class="toc-summary__chips">standard deviation · prediction interval · confidence interval · do not lean on a single measure</p><span class="toc-summary__sub">Key formulas</span><div class="toc-summary__math"><span class="arithmatex">\(\hat\theta \pm 1.96\,\tau\)</span><span class="arithmatex">\(\hat\mu \pm t_{K-1,\,0.975}\sqrt{SE_{\hat\mu}^2 + \hat\tau^2}\)</span></div>'
---
# Heterogeneity Variance τ² and Which Measure to Use

> **Chapter 5 · Between-Study Heterogeneity** · _AI-generated study companion to Harrer, Cuijpers, Furukawa & Ebert's *Doing Meta-Analysis with R* — not authoritative; trust the book._

<div class="ep-nav" markdown>

[← Higgins & Thompson's I² and the H² Statistic](../chapter-5/i-squared-and-h.md){ .md-button }

[Assessing Heterogeneity in R (incl. Prediction Intervals) →](../chapter-5/assessing-heterogeneity-in-r.md){ .md-button }

</div>

$Q$ tells you *whether* there's excess scatter; $I^2$ tells you what *fraction* of the scatter is heterogeneity. Neither tells you the one thing a decision-maker actually wants: **how far apart are the true effects, in the units I care about?** That is what $\tau^2$ — and especially its square root $\tau$ — answers. $\tau^2$ is the **variance of the distribution of true effects**; $\tau$ is its **standard deviation**, expressed on the very same scale as the effect size. If your effect metric is Hedges' $g$, then $\tau$ is a spread in $g$-units you can reason about directly. This lesson also settles the chapter's practical question: *which* of these measures should you report? (Answer: not just one.)

## The formula

$\tau^2$ is not a rescaling of $Q$ — it is the between-study variance parameter itself, estimated (REML, Paule–Mandel, DerSimonian–Laird, etc.; see Chapter 4). Its value is used two ways. First, as an interpretable range. Because $\tau$ is a standard deviation in the effect metric, you can build an interval of *plausible true effects*:

$$\hat\theta \pm 1.96\,\tau$$

- $\hat\theta$ — the pooled effect.
- $\tau$ — the standard deviation of true effects, in effect-size units.
- $1.96$ — the normal 97.5th percentile, so the interval covers ~95% of the true-effect distribution.

Second, and more rigorously, $\tau^2$ feeds the **prediction interval** — the range a *future* study's effect is expected to fall in — by combining true-effect spread with the uncertainty in the pooled mean:

$$\hat\mu \pm t_{K-1,\,0.975}\sqrt{SE_{\hat\mu}^2 + \hat\tau^2}$$

- $\hat\mu$ — the random-effects pooled mean.
- $\hat\tau^2$ — the estimated between-study variance.
- $SE_{\hat\mu}^2$ — the squared standard error of the pooled mean (uncertainty in $\hat\mu$ *itself*).
- $t_{K-1,\,0.975}$ — the $t$ multiplier with $K-1$ degrees of freedom.
- $\sqrt{SE_{\hat\mu}^2 + \hat\tau^2}$ — the standard deviation of the prediction interval, $SD_\text{PI}$.

What the formula is telling us: a future effect can miss $\hat\mu$ both because true effects vary ($\hat\tau^2$) *and* because we don't know $\hat\mu$ exactly ($SE_{\hat\mu}^2$). The prediction interval adds both, so it is always wider than the confidence interval — and unlike a CI, it does not shrink toward zero as you add studies, because $\hat\tau^2$ stays put.

!!! note "Simplify"
    A **confidence interval** answers "where is the *average* true effect?" — it narrows with more data. A **prediction interval** answers "where would the *next study's* effect likely land?" — it stays wide because the world is genuinely variable. Reporting a CI as if it were a PI is the classic overconfidence trap: it hides the study-to-study variability the CI was never meant to capture.

## Worked example — plausible-effects interval for ThirdWave

The book's `m.gen` gives $\hat\theta = 0.58$ and $\tau = 0.29$:

```r
m.gen$TE.random    ## [1] 0.5771158    # pooled g
m.gen$tau          ## [1] 0.2863311    # tau, on the g scale
```

!!! example "95% interval of plausible true effects"
    Lower: $0.58 - 1.96 \times 0.29 = 0.01$.
    Upper: $0.58 + 1.96 \times 0.29 = 1.15$.
    So true effects plausibly range from ~0.01 to ~1.15 in Hedges' $g$ — from *nearly nothing* to *large*. The pooled 0.58 is a real center, but the spread it summarizes is wide.

## Which measure should I report?

The book weighs each against one criterion: robustness to study count and precision.

- **$Q$ / the $Q$-test** — sensitive to both $K$ and study precision; never rely on it alone.
- **$I^2$** — insensitive to $K$, and widely understood, so *do* report it (with a CI). But it is a *proportion*, not an absolute amount, and still drifts toward 100% as studies grow large. $H^2$ shares these caveats.
- **$\tau^2$ / $\tau$** — insensitive to *both* $K$ and precision, so it doesn't inflate as studies grow. Its weakness is interpretability: is $\tau^2 = 0.08$ a lot? Hard to say in the abstract.
- **Prediction intervals** — the book's fix for that weakness. A PI turns $\tau^2$ into a concrete, decision-relevant range: *where will future effects land?* If the PI sits entirely on the beneficial side, the intervention is expected to help across the studied contexts; **if the PI crosses zero, future studies could find no effect — or harm** (though the book notes broad PIs are common, so this is a caution, not an automatic veto).

The book's recommendation: **do not lean on a single measure.** At minimum report **$I^2$ (with CI)** *and* a **prediction interval**, and interpret them together.

!!! tip "▶ Verifying a meta-analysis"
    - **Only $I^2$ reported, no prediction interval → incomplete.** $I^2$ is a proportion; without a PI you can't tell whether the true effects span a trivial or a huge range. Ask for the PI.
    - **Prediction interval crosses zero, but the abstract says "effective" → challenge.** A supplement whose PI includes no-effect or harm cannot be sold as reliably beneficial across contexts, even with a "significant" pooled effect.
    - **CI presented *as* the range of effects → reject.** The narrow confidence interval is about the *average*; the wider prediction interval is the study-to-study range. Conflating them overstates certainty.
    - **$\tau^2$ from < 10 studies → treat cautiously.** Its CI is very wide and it's often pinned near 0 spuriously; a small-$k$ "$\tau^2 = 0$" is not proof of homogeneity.
    - **$\tau$ never converted to the effect metric → ask for it.** $\tau$ is the only measure in real units — a reviewer should see the plausible-effects range, not just percentages.

Next: reading all of these — $\tau^2$, $I^2$, $H$, $Q$, and the prediction interval — straight off the `{meta}` summary in R.


<div class="ep-nav" markdown>

[← Higgins & Thompson's I² and the H² Statistic](../chapter-5/i-squared-and-h.md){ .md-button }

[Assessing Heterogeneity in R (incl. Prediction Intervals) →](../chapter-5/assessing-heterogeneity-in-r.md){ .md-button }

</div>
