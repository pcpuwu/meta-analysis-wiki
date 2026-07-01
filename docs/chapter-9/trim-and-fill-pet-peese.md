---
summary: '<p>Funnel plots and Egger&#x27;s test tell you whether small-study effects exist. What you want to know is how much they matter — is the pooled effect distorted a little, or d…</p><span class="toc-summary__sub">Key ideas</span><p class="toc-summary__chips">how much · bias-corrected · proxy · mirror-image · 8 studies · intercept</p><span class="toc-summary__sub">Key formulas</span><div class="toc-summary__math"><span class="arithmatex">\(\theta_k = \beta_0 + \beta_1 SE_{\theta_k}\)</span><span class="arithmatex">\(\theta_k = \beta_0 + \beta_1 SE_{\theta_k}^2\)</span></div>'
---
# Trim-and-Fill and PET-PEESE

> **Chapter 9 · Publication Bias** · _AI-generated study companion to Harrer, Cuijpers, Furukawa & Ebert's *Doing Meta-Analysis with R* — not authoritative; trust the book._

<div class="ep-nav" markdown>

[← Egger's Test & Peters' Test](../chapter-9/eggers-test.md){ .md-button }

[P-Curve →](../chapter-9/p-curve.md){ .md-button }

</div>

Funnel plots and Egger's test tell you *whether* small-study effects exist. What you want to know is **how much** they matter — is the pooled effect distorted a little, or does it evaporate once you correct for the imbalance? These two methods estimate a **bias-corrected** effect. Crucial framing: they correct for *small-study effects*, only a **proxy** for publication bias. The corrected number is a **sensitivity analysis — a "what if the asymmetry were bias" figure — not the truth.**

## Duval & Tweedie trim-and-fill

The idea (Duval & Tweedie 2000) is almost mechanical: **impute the studies that are "missing" from the asymmetric side until the funnel is symmetric**, then re-pool including the imputed points. Two steps:

- **Trim.** Identify the outlying studies on the heavy side (in ThirdWave, the small high-effect studies on the right), remove them, and recompute the pooled effect *without* them (usually fixed-effect).
- **Fill.** Treat that recomputed effect as the true centre. For each trimmed study, add a **mirror-image** on the opposite side — centre 0.5 and a trimmed study of 0.8 gives a mirror of 0.2. The funnel is now symmetric; re-pool on **all** points (trimmed + imputed), typically random-effects. That is the corrected estimate.

!!! warning "Trim-and-fill breaks under high heterogeneity"
    The method is **unreliable when between-study heterogeneity is large** (Peters et al. 2007; Terrin et al. 2003). When studies don't share one true effect, even legitimate large studies sit far from the mean, so they get trimmed and mirrored even though publication bias has nothing to do with them — producing invalid corrections. Always check $I^2$ first. In ThirdWave, `m.gen$I2` = 0.63 (63%) — substantial, so the corrected number here is already on shaky ground.

```r
# Check heterogeneity first — trim-and-fill degrades when this is high
m.gen$I2
#> [1] 0.6263947

# Trim-and-fill on all studies, and a sensitivity run with the two outliers dropped
tf        <- trimfill(m.gen)
tf.no.out <- trimfill(update(m.gen, subset = -c(3, 16)))
summary(tf)
```
```text
## Number of studies combined: k = 26 (with 8 added studies)
##                         SMD           95%-CI    t p-value
## Random effects model 0.3428 [0.1015; 0.5841] 2.93  0.0072
## - Trim-and-fill method to adjust for funnel plot asymmetry
```

Trim-and-fill imputed **8 studies** (all with very low or negative effects) and pulled the estimate from $g = 0.58$ down to $g = 0.34$ — still significant, but much smaller. Dropping the two known outliers first (`tf.no.out`) gives essentially the same corrected value, $g = 0.34$. So the method says the original pool was overestimated by small-study effects — *likely* publication bias, but other causes remain possible, and if so the correction is invalid.

![Contour-enhanced funnel plots after trim-and-fill: the open (unfilled) circles are the imputed "missing" studies added on the left to restore symmetry.](unnamed-chunk-228-1.png){ .slide }
_Funnel plots after trim-and-fill, with and without outliers — imputed studies shown as open circles — *Doing Meta-Analysis with R* (Harrer et al.)._
{ .slide-cap }

## PET-PEESE

A newer regression-based corrector (Stanley & Doucouliagos 2014), popular where SMDs dominate (psychology, education). It is two regressions.

**PET** (precision-effect test) regresses effect on standard error:

$$\theta_k = \beta_0 + \beta_1 SE_{\theta_k}$$

weighted by inverse variance $w_k = 1/s_k^2$. Note this is the *same* regression as Egger's — but now the quantity of interest is the **intercept** $\beta_0$, the **limit effect**: the expected effect of a study with **zero standard error**. A study measured without sampling error would show the true effect, so $\hat\theta_{\text{PET}} = \hat\beta_0$ is read as the effect corrected for small-study effects.

**PEESE** is identical but uses the **squared** standard error (the variance) as predictor:

$$\theta_k = \beta_0 + \beta_1 SE_{\theta_k}^2$$

!!! note "Simplify"
    Why two models and an if-else? PET is accurate when the true effect is really **zero**; PEESE is better when it is **non-zero**. Stanley's rule combines them: run PET; if PET's intercept is significantly positive in a one-sided test at $\alpha=0.05$ (in a two-sided `lm`, that means $p<0.1$ **and** $\hat\beta_0 > 0$), report **PEESE**'s intercept; otherwise report **PET**'s. That is all equation 9.9 encodes — pick PEESE when there's plausibly a real effect, PET when there may be none.

```r
# No canned PET-PEESE in {meta}; fit weighted lm's by hand.
# Use the Pustejovsky-Rodgers corrected SE (not correlated with the effect).
dat.petpeese$w_k <- 1 / dat.petpeese$seTE_c^2      # inverse-variance weights

pet   <- lm(TE ~ seTE_c,  weights = w_k, data = dat.petpeese)  # predictor: SE
peese <- lm(TE ~ seTE_c2, weights = w_k, data = dat.petpeese)  # predictor: SE^2
summary(pet)$coefficients
```
```text
##              Estimate Std. Error   t value     Pr(>|t|)
## (Intercept) -1.353476   0.443164 -3.054119 0.0075732464   # PET limit effect g = -1.35
## seTE_c      11.190288   2.566719  4.359764 0.0004862409
```

PET's intercept is $g = -1.35$: significant but **negative**, so per the rule we stay with PET. Yet $g = -1.35$ is not credible — every observed effect was positive, and this says the intervention is strongly **harmful**. That is a textbook case of PET-PEESE **over-correcting** (Carter et al. 2019); PEESE is also negative ($g = -0.44$). The book's guidance: when the correction lands implausibly negative, don't read it as a point estimate — conclude PET-PEESE indicates **no effect** (set $\hat\theta$ to 0).

!!! warning "PET-PEESE's failure zone is exactly the common case"
    PET-PEESE performs badly when studies are few ($K < 20$) *and* heterogeneity is high ($I^2 > 80\%$) (Stanley 2017) — and it can even *over-estimate* when there is no bias. Most meta-analyses are small and heterogeneous, so the book does **not** recommend PET-PEESE as the *only* corrector. (The related **limit meta-analysis**, Rücker et al. 2011, via `metasens::limitmeta`, is a more sophisticated cousin that explicitly models $\tau^2$; on ThirdWave it too shrinks the effect to ~0.) The hand-rolled `lm` also uses a multiplicative error model that isn't ideal for meta-data; `metafor::rma.uni` with the SE as a moderator is a better sensitivity check.

!!! tip "▶ Verifying a meta-analysis"
    - **Corrected estimate sold as "the real effect."** Trim-and-fill and PET-PEESE outputs are *what-if* sensitivity numbers, not truth. If a review reports the trim-and-fill value as the headline effect, challenge it.
    - **Trim-and-fill with high $I^2$.** Check $I^2$ was reported *before* the correction. Trim-and-fill on $I^2 \approx 63\%$+ data is unreliable — the imputed studies may be heterogeneity, not the file drawer.
    - **PET-PEESE on few, heterogeneous studies.** $K < 20$ and $I^2 > 80\%$ is its worst case; a wild value (flipping sign to "harmful") is over-correction, not a finding. Read it as "no effect."
    - **Only one corrector run.** One method is not enough (see the final lesson). Ask whether the estimate is *stable* across trim-and-fill, PET-PEESE, and a selection model — divergence is the real signal.
    - **Egger's SMD correction skipped.** PET-PEESE should use the Pustejovsky–Rodgers corrected SE for SMD outcomes, or its asymmetry input is artefactual.

Next: **p-curve** — a completely different lens that ignores effect sizes and asks whether the *significant p-values* themselves carry evidential value.


<div class="ep-nav" markdown>

[← Egger's Test & Peters' Test](../chapter-9/eggers-test.md){ .md-button }

[P-Curve →](../chapter-9/p-curve.md){ .md-button }

</div>
