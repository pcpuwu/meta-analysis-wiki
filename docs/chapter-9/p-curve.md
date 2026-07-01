---
summary: '<p>Every method so far (funnel, Egger, trim-and-fill, PET-PEESE) shares one assumption: that publication bias operates through effect sizes — small studies with big effec…</p><span class="toc-summary__sub">Key ideas</span><p class="toc-summary__chips">effect sizes · P-curve · the p-value crossing 0.05 · true effect · uniformly distributed · right-skewed</p><span class="toc-summary__sub">Key formula</span><div class="toc-summary__math"><span class="arithmatex">\(\chi^2_{2K} = -2 \sum_{k=1}^{K} \log(pp_k)\)</span></div>'
---
# P-Curve

> **Chapter 9 · Publication Bias** · _AI-generated study companion to Harrer, Cuijpers, Furukawa & Ebert's *Doing Meta-Analysis with R* — not authoritative; trust the book._

<div class="ep-nav" markdown>

[← Trim-and-Fill and PET-PEESE](../chapter-9/trim-and-fill-pet-peese.md){ .md-button }

[Selection Models →](../chapter-9/selection-models.md){ .md-button }

</div>

Every method so far (funnel, Egger, trim-and-fill, PET-PEESE) shares one assumption: that publication bias operates through **effect sizes** — small studies with big effects survive. **P-curve** (Simonsohn, Nelson & Simmons 2014) argues that this misses the real driver. In practice, what gets a paper published is not the effect size but **the p-value crossing 0.05** ("significant $p$, or no PhD"). To a small-study method there is no difference between $p=0.049$ and $p=0.051$; to a researcher that gap is the difference between publishable and file-drawered. P-curve therefore ignores effect sizes and non-significant studies entirely and asks a sharper question: **do the significant p-values in this meta-analysis carry evidential value, or are they a mirage produced by selective reporting and $p$-hacking?**

## The core idea: the shape of the significant p-values

A **p-curve** is a histogram of the significant p-values in your data ($p<0.05$, split into bins like $<0.01, <0.02, \dots$). Its shape depends on the **true effect** behind the studies:

- **No true effect** ($\theta = 0$): p-values are **uniformly distributed** — $p=0.04$ is exactly as likely as $p=0.01$. The p-curve is **flat**. (This is why, under the null, exactly 5% of tests come out $p<0.05$ by chance — the false-positive rate.)
- **A true effect exists**: highly significant results ($p=0.01$) become **more** likely than barely-significant ones ($p=0.049$), so the curve is **right-skewed**. This holds even for badly under-powered studies — the p-curve is very sensitive to a real effect.
- **$p$-hacking**: analysts tweak until they *just* clear 0.05, then stop. That over-represents p-values just under 0.05 and produces a **left-skewed** curve.

So: right-skew = evidential value; flat = no effect; left-skew = p-hacking. Uniquely among these methods, p-curve **explicitly controls for $p$-hacking**, which the small-study methods cannot.

![Simulated p-curves: a flat curve when the true effect is zero (top row), and increasingly right-skewed curves as the true effect and sample size grow.](pcurve-1.png){ .slide }
_Fig. 9.1 — p-curves for varying study sample size and true effect — *Doing Meta-Analysis with R* (Harrer et al.)._
{ .slide-cap }

## The tests

P-curve analysis runs two families of test on the significant p-values.

**Test for right-skewness** (is there evidential value?). First a crude **binomial test** splits the curve at 0.025 and asks whether low p-values ($<0.025$) outnumber high ones — but dichotomizing loses information. The main test uses **Fisher's method** on the $pp$-values. Each significant $p$ is rescaled to a $pp$-value on $[0,1]$ measuring how extreme it is *among significant results* (for continuous outcomes, $pp = p \times 20$). Then:

$$\chi^2_{2K} = -2 \sum_{k=1}^{K} \log(pp_k)$$

- $pp_k$ — the rescaled $pp$-value of study $k$.
- $K$ — the number of significant studies; the statistic has $2K$ degrees of freedom.
- A **significant** $\chi^2$ means the $pp$-values are right-skewed → evidential value present.

**Test for flatness / 33% power** (is evidential value *absent*?). A non-significant right-skewness test is ambiguous — either no effect, *or* too few studies to detect the skew. So flatness flips the null: is the curve flatter than a **tiny** effect (detectable with just 33% power) would produce? A significant flatness test means even a negligible effect can be ruled out.

!!! note "Simplify"
    You never compute these by hand. The takeaways: (1) right-skewness significant → your significant studies reflect a **real** effect; (2) flatness significant → the effect is **absent or negligible**; (3) *neither* significant → a **"no-no"** case: can't confirm an effect, can't rule out a small one — usually because there are too few studies. A **half p-curve** test (using only $p<0.025$) is also run as a guard against *ambitious* p-hacking that pushes results to be highly, not just barely, significant.

## In R

```r
library(dmetar); library(meta)

# Remove the two known outliers first — p-curve is unreliable under high I^2
m.gen_update <- update(m.gen, subset = -c(3, 16))
pcurve(m.gen_update)
```
```text
## - Total number of p<0.05 studies included: k = 9 (56.25%)
## - Total number of studies with p<0.025: k = 8 (50%)
##                     pBinomial  zFull pFull  zHalf pHalf
## Right-skewness test     0.020 -3.797 0.000 -2.743 0.003
## Flatness test           0.952  1.540 0.938  3.422 1.000
## Power Estimate: 66% (31.1%-87.8%)
## - Evidential value present: yes
## - Evidential value absent/inadequate: no
```

All three right-skewness tests are significant (binomial $p=0.02$, full $p<0.001$, half $p=0.003$) and all flatness tests are non-significant — so **evidential value is present**: the ThirdWave effect is not a selective-reporting mirage. The accompanying plot (`unnamed-chunk-247-1.png`) shows a visibly right-skewed solid line above the flat "null" (dotted) and "33% power" (dashed) references.

P-curve can also **estimate the effect size** (`effect.estimation = TRUE`, supplying each study's `N`): it searches candidate effects for the one whose $pp$-values are most uniform, using a non-central distribution and a Kolmogorov–Smirnov $D$ metric. For ThirdWave this gives $d = 0.389$ — a bit below the pooled $g=0.45$ (outliers removed), but consistent with a genuine effect. Trust the estimate only when the search plot is a clean **V-shape**; an erratic or monotone line means the search space (`dmax`) was too narrow.

## What p-curve can't do

- It **assumes no (or low) heterogeneity** — unrealistic in practice. Van Aert et al. (2016) recommend using it only when $I^2 < 50\%$; that is why the book **dropped the two outliers** first (with them, $I^2 = 63\%$). The better fix is homogeneous subgroups.
- It needs a **minimum number of significant** effects; with few, you land in the "no-no" case.
- It estimates the effect of the **significant** studies, not of all studies in the meta-analysis.
- On ThirdWave p-curve says "real effect" while PET-PEESE and limit meta-analysis said "≈ zero" — a live reminder that the methods genuinely disagree.

!!! tip "▶ Verifying a meta-analysis"
    - **P-curve run on heterogeneous data.** If $I^2 > 50\%$ and no outlier-removal or subgrouping was done, the result is untrustworthy — ask for the $I^2$ and how it was handled.
    - **"No-no" spun as a pass.** Neither test significant does **not** mean "no bias / effect confirmed" — it means *inconclusive, need more studies*. Watch for this being reported as reassurance.
    - **Effect-estimate without the V-plot.** A p-curve $d$ estimate is only valid if the search plot is a clean V; demand to see it, and check `dmax` was wide enough.
    - **Scope confusion.** P-curve speaks only to the *significant* studies' evidential value — it does not certify the pooled effect over *all* studies, and it does not by itself prove publication bias is absent.
    - **Use it as a complement, not a verdict.** When p-curve says "evidential value" but PET-PEESE/selection models say "≈ zero," that disagreement *is* the finding — the corrected effect is genuinely uncertain.

Next: **selection models** — instead of a proxy, model the publication filter itself as an explicit function of the p-value.


<div class="ep-nav" markdown>

[← Trim-and-Fill and PET-PEESE](../chapter-9/trim-and-fill-pet-peese.md){ .md-button }

[Selection Models →](../chapter-9/selection-models.md){ .md-button }

</div>
