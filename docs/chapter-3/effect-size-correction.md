---
summary: '<p>So far we&#x27;ve assumed the only thing separating an observed effect from the truth is sampling error — random noise that shrinks as samples grow.</p><span class="toc-summary__sub">Key ideas</span><p class="toc-summary__chips">sampling error · systematic · attenuation · range restriction · dilutes · 3. Range restriction</p><span class="toc-summary__sub">Key formulas</span><div class="toc-summary__math"><span class="arithmatex">\(r_{xy_c} = \frac{r_{xy}}{\sqrt{r_{xx}}} \qquad \text{SMD}_c = \frac{\text{SMD}}{\sqrt{r_{xx}}}\)</span><span class="arithmatex">\(U = \frac{s_{\text{unrestricted}}}{s_{\text{restricted}}} \qquad r_{xy_c} = \frac{U \times r_{xy}}{\sqrt{(U^2-1)r_{xy}^2+1}}\)</span></div>'
---
# Effect Size Correction: Bias, Unreliability, Range Restriction

> **Chapter 3 · Effect Sizes** · _AI-generated study companion to Harrer, Cuijpers, Furukawa & Ebert's *Doing Meta-Analysis with R* — not authoritative; trust the book._

<div class="ep-nav" markdown>

[← Incidence Rate Ratios](../chapter-3/incidence-rate-ratios.md){ .md-button }

[Common Problems: Data Formats & the Unit-of-Analysis Problem →](../chapter-3/effect-size-data-problems.md){ .md-button }

</div>

So far we've assumed the only thing separating an observed effect from the truth is **sampling error** — random noise that shrinks as samples grow. But some distortions are **systematic**: they don't wash out with more data, they push the estimate in a consistent direction. That is **bias**, and the book covers three kinds you can correct *before* pooling: the small-sample bias of standardized mean differences, **attenuation** from unreliable measurement, and **range restriction**. Two of the three are rare in biomedical work — but knowing when a correction *should* (or should not) have been applied is squarely a reviewer's job.

## The formula

**1. Small-sample bias → Hedges' $g$.** An uncorrected SMD (Cohen's $d$) runs *upward* in small studies — it overstates the true effect, badly when $n \leq 20$. The correction multiplies by a factor just under 1:

$$g = \text{SMD} \times \left(1-\frac{3}{4n-9}\right)$$

$n$ is the total sample size. $g$ is *always* smaller than the raw SMD, and the gap grows as $n$ shrinks — for large studies the factor is essentially 1 and $g \approx d$.

![Two curves versus sample size: the uncorrected SMD stays flat at 0.2 while Hedges' g dips well below it at small n and converges up to 0.2 as n grows.](dtog-1.png){ .slide }
_Corrected (Hedges' $g$) vs uncorrected SMD of 0.2 across sample sizes — Fig. 3.5, *Doing Meta-Analysis with R* (Harrer et al.)._
{ .slide-cap }

**2. Unreliability → correction for attenuation.** No instrument measures perfectly; measurement error **dilutes** a correlation or SMD, so you *underestimate* the true effect. If you know an instrument's reliability $r_{xx}$ (test–retest correlation, between 0 and 1), you can inflate the effect back:

$$r_{xy_c} = \frac{r_{xy}}{\sqrt{r_{xx}}} \qquad \text{SMD}_c = \frac{\text{SMD}}{\sqrt{r_{xx}}}$$

If both variables in a correlation are unreliable, divide by $\sqrt{r_{xx}}\sqrt{r_{yy}}$. Crucially, the **standard error is corrected the same way** — $SE_c = SE/\sqrt{r_{xx}}$ — so the correction inflates the effect *and* its uncertainty together (it doesn't manufacture false precision).

**3. Range restriction.** When a study's sample varies less in $x$ than the target population does (e.g. only 65–69-year-olds when the question is about "older adults"), correlations shrink — with no variation in $x$, $x$ can't predict anything. Let $U$ be the ratio of the population SD to the restricted study SD:

$$U = \frac{s_{\text{unrestricted}}}{s_{\text{restricted}}} \qquad r_{xy_c} = \frac{U \times r_{xy}}{\sqrt{(U^2-1)r_{xy}^2+1}}$$

The same form corrects an SMD, and the $SE$ scales by $r_{xy_c}/r_{xy}$ (the ratio of corrected to raw effect).

!!! note "Simplify"
    All three do the same thing — nudge a *systematically off* estimate back toward truth, and re-scale its $SE$ to match. **Hedges' $g$** trims the small-$n$ over-statement (correction < 1, effect gets smaller). **Attenuation** and **range restriction** both *un-shrink* effects that measurement error or a too-narrow sample squashed (effect gets larger). The catch: the last two need numbers — reliabilities, a population SD — that studies rarely report, so they're often applied with *assumed* values, which is exactly where an auditor should get nervous.

## Worked example

!!! example "Three corrections, in numbers"
    - **Hedges' $g$:** an SMD of $0.5$ from a study of $n = 30$ becomes $g = 0.5 \times (1 - 3/(4\cdot30 - 9)) = 0.486$ — a modest trim.
    - **Attenuation:** an SMD of $0.65$ with instrument reliability $r_{xx}=0.8$ corrects *up* to $0.65/\sqrt{0.8} = 0.727$, and its $SE$ rises from $0.18$ to $0.201$.
    - **Range restriction:** a correlation $r = 0.34$ with $s_{\text{restricted}}=11$, $s_{\text{unrestricted}}=18$ gives $U = 1.64$ and corrects *up* to $0.509$, $SE$ from $0.09$ to $0.135$.

## In R

```r
library(esc)
# Small-sample correction: uncorrected SMD 0.5 from a study of n = 30
hedges_g(0.5, 30)
```
```text
## [1] 0.4864865
```
```r
# Attenuation: inflate an SMD (and its SE) for instrument unreliability
smd <- 0.65; se_smd <- 0.18; r_xx <- 0.8
smd_c <- smd / sqrt(r_xx)          # corrected effect
se_c  <- se_smd / sqrt(r_xx)       # corrected SE (rises too)
c(smd_c = smd_c, se_c = se_c)
```
```text
## smd_c 0.7267221   se_c 0.2012461
```

`hedges_g` applies the small-sample factor directly. The attenuation block shows the effect *and* the $SE$ both growing — the intended behaviour, since we've folded in an assumed measurement error.

!!! tip "▶ Verifying a meta-analysis"
    - **Small trials, uncorrected SMDs.** If the corpus has pilot studies with $n \leq 20$ and effects were pooled as raw $d$, they're inflated — ask for Hedges' $g$. This is the *only* one of the three corrections that's routine in biomedicine; its absence is a real flag.
    - **Attenuation correction in a biomedical pool.** It's rare outside fields like organizational psychology. If your supplement pipeline reports reliability-corrected effects, challenge it hard — and check whether $r_{xx}$ was *reported* by each study or *assumed*. An off-target assumed reliability distorts effects substantially.
    - **Corrections applied to only some studies.** You cannot correct a subset — reliability or range-restriction corrections must be applied to **every** effect size or none. A mixed corpus is invalid.
    - **Effect inflated but $SE$ left alone.** A correct attenuation/range-restriction step raises the $SE$ too. If a corrected effect kept its original (tighter) $SE$, that's false precision — reject it.
    - **Range-restriction with a guessed population SD.** The correction is very sensitive to $s_{\text{unrestricted}}$; ask where that number came from and whether the conclusion survives a plausible range.

Next: the practical headaches before pooling even starts — **mismatched data formats** and the **unit-of-analysis problem**.


<div class="ep-nav" markdown>

[← Incidence Rate Ratios](../chapter-3/incidence-rate-ratios.md){ .md-button }

[Common Problems: Data Formats & the Unit-of-Analysis Problem →](../chapter-3/effect-size-data-problems.md){ .md-button }

</div>
