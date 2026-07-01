---
summary: '<p>Subgroup findings are where meta-analyses over-claim most often: &quot;the effect was significant in the high-dose subgroup but not the low-dose one,&quot; offered as proof that…</p><span class="toc-summary__sub">Key ideas</span><p class="toc-summary__chips">differ from each other · underpowered · larger · 47% power · difference · risk-of-bias plots</p><span class="toc-summary__sub">Key formula</span><div class="toc-summary__math"><span class="arithmatex">\(\sigma_{\text{diff}} = \sqrt{\sigma_{\theta_1}^2 + \sigma_{\theta_2}^2}\)</span></div>'
---
# Power for Subgroup Analyses

> **Chapter 14 · Power Analysis** · _AI-generated study companion to Harrer, Cuijpers, Furukawa & Ebert's *Doing Meta-Analysis with R* — not authoritative; trust the book._

<div class="ep-nav" markdown>

[← Power in Meta-Analysis: Fixed & Random Effects](../chapter-14/power-in-meta-analysis.md){ .md-button }

[Risk-of-Bias Data & Summary Plots →](../chapter-15/rob-summary-plots.md){ .md-button }

</div>

Subgroup findings are where meta-analyses over-claim most often: "the effect was significant in the high-dose subgroup but not the low-dose one," offered as proof that dose matters. But a subgroup analysis is not asking whether *each* group has an effect — it is asking whether the two groups **differ from each other**, and that is a much harder question to answer with confidence. Detecting a *difference between* two pooled estimates needs far more studies than detecting a single overall effect, because you are now fighting the uncertainty of *two* estimates at once. The single most common way subgroup claims go wrong is being **underpowered**: the difference test simply never had the sensitivity to conclude anything, yet the split is read as if it did. This lesson gives you the tool to check.

The intuition: to say the overall effect is non-zero, you compare one pooled estimate against zero. To say two subgroups differ, you compare pooled estimate A against pooled estimate B — and the *difference* carries the noise of both. Each subgroup also contains only a fraction of your studies, so each pooled estimate is individually less precise than the whole. Less precision on both sides, differenced together, is why the bar is so high.

## The formula — what the test is up against

A subgroup difference test asks whether the gap between two group effects, $\theta_1 - \theta_2$, is significantly different from zero. The gap has its own standard error, built from *both* groups' standard errors:

$$\sigma_{\text{diff}} = \sqrt{\sigma_{\theta_1}^2 + \sigma_{\theta_2}^2}$$

- $\theta_1, \theta_2$ — the pooled effects in subgroup 1 and subgroup 2.
- $\sigma_{\theta_1}, \sigma_{\theta_2}$ — the standard errors of those two pooled effects.
- $\sigma_{\text{diff}}$ — the standard error of the *difference*. Because two variances add under the square root, $\sigma_{\text{diff}}$ is always **larger** than either group's SE alone — so the difference is harder to distinguish from zero than either effect is.

Power then follows the same normal-CDF machinery as the overall case, but applied to the difference: the quantity $(\theta_1 - \theta_2)/\sigma_{\text{diff}}$ must reach 1.96 to be significant. Because $\sigma_{\text{diff}}$ is inflated by combining two uncertainties, that ratio is small unless the true between-group difference is large *and* both subgroups are well estimated.

!!! note "Simplify"
    Think of it as a signal-to-noise problem where the noise doubles up. To detect an *overall* effect you divide one effect by one SE. To detect a *difference* you divide a (usually smaller) gap by a *combined* SE that has soaked up the uncertainty of both subgroups. Two things work against you at once — the signal is smaller (a difference between two effects is typically less than either effect) and the noise is bigger. That is why a pool that is comfortably powered for its overall effect can be hopelessly underpowered to split.

## Worked example

!!! example "Two subgroups, a 0.36 gap you can't yet see"
    Suppose subgroup 1 has a pooled effect of SMD = 0.30 (SE 0.13) and subgroup 2 an effect of SMD = 0.66 (SE 0.14) — a real difference of 0.36. Run the subgroup power analysis and it reports only **47% power**: even though the two effects look clearly different, the test would fail to confirm the gap more than half the time. The function also back-solves the threshold: to reach the 80% standard *with these standard errors*, the true difference would need to be at least **0.54**. A 0.36 gap is simply too small to detect at this precision — you would need more (or larger) studies in each arm to shrink the SEs.

## In R

The `power.analysis.subgroup` function in `{dmetar}` (implementing Hedges & Pigott, 2004) takes the two subgroups' pooled effects and their standard errors:

```r
power.analysis.subgroup(TE1 = 0.30,    # pooled effect, subgroup 1 (SMD)
                        TE2 = 0.66,    # pooled effect, subgroup 2 (SMD)
                        seTE1 = 0.13,  # its standard error, subgroup 1
                        seTE2 = 0.14)  # its standard error, subgroup 2
```
```text
## Minimum effect size difference needed for sufficient power: 0.536 (input: 0.36)
## Power for subgroup difference test (two-tailed): 46.99%
```

Two numbers matter. `Power for subgroup difference test` (47%) is what your planned design would actually achieve — well under 80%. `Minimum effect size difference needed` (0.54) is the smallest true gap this precision *could* reliably detect; since your assumed gap (0.36) is smaller, the test is underpowered. The function also plots power against the between-group difference, marking your scenario:

![Subgroup power curve: power rises with the size of the between-group effect difference; the red dot marks a 0.36 difference at only 47% power, below the 80% dashed line; power reaches 80% only near a 0.54 difference.](unnamed-chunk-467-1.png){ .slide }
_Power as a function of the subgroup effect-size difference, `power.analysis.subgroup(TE1 = 0.30, TE2 = 0.66, ...)` — Fig. 14.x, *Doing Meta-Analysis with R* (Harrer et al.)._
{ .slide-cap }

Read the curve as the price of resolution: to *resolve* a difference you need to be far to the right, and with these standard errors the 80% line sits out near 0.54. Shrinking the two standard errors (more or larger studies per subgroup) shifts the whole curve left, lowering the difference you can detect.

## The practical implication

Subgroup differences are chronically over-claimed because the reader's eye compares "significant vs. not significant" across the two panels — but that is not a difference test, and the difference test usually lacks the power to back the story up. Two subgroups can genuinely differ and yet the formal test comes back non-significant simply because there were not enough studies to resolve it. Conversely, a "significant" subgroup difference from a thin pool deserves scrutiny for the opposite reason (multiple splits, small $K$). Either way, the honest question is always: *did this split have the power to say what it claims?*

!!! tip "▶ Verifying a meta-analysis"
    - **"Significant in one subgroup, not the other" sold as a difference.** This is the classic error — comparing two $p$-values is *not* testing whether the groups differ. Demand the formal subgroup **difference** test (its $p$-value, or `power.analysis.subgroup`); if it was never run, the dose/formulation/population claim is unsupported.
    - **A null subgroup difference read as "the groups are the same."** With few studies per arm, the difference test is almost always underpowered (47% here for a real 0.36 gap). Before accepting "no moderation," ask what difference the analysis *could* have detected at 80% — if that threshold (0.54 here) exceeds any plausible real difference, the null is uninformative.
    - **Many subgroups, small $K$.** Each split halves (or worse) the studies feeding each estimate, inflating both SEs and $\sigma_{\text{diff}}$. A pool of 8 RCTs carved into four dose bands has almost no power to distinguish them — treat any resulting "the effect is concentrated in subgroup X" as exploratory, not confirmatory.
    - **Post-hoc subgroup power to rescue a null.** As with overall power, computing subgroup power *after* seeing the result is circular. Insist on the *a priori* minimum-detectable-difference framing instead — it is the number that tells you whether the split was ever worth trusting.

Next chapter: **risk-of-bias plots** — turning per-study bias judgments into the traffic-light and summary graphics reviewers scan first.


<div class="ep-nav" markdown>

[← Power in Meta-Analysis: Fixed & Random Effects](../chapter-14/power-in-meta-analysis.md){ .md-button }

[Risk-of-Bias Data & Summary Plots →](../chapter-15/rob-summary-plots.md){ .md-button }

</div>
