---
summary: '<p>Eyeballing a funnel is subjective — there is no rule for &quot;too asymmetric.&quot; Egger&#x27;s regression test (Egger et al. 1997) makes the same judgement quantitative.</p><span class="toc-summary__sub">Key ideas</span><p class="toc-summary__chips">Egger&#x27;s regression test · response · z-score · predictor · precision · intercept</p><span class="toc-summary__sub">Key formulas</span><div class="toc-summary__math"><span class="arithmatex">\(\frac{\hat\theta_k}{SE_{\hat\theta_k}} = \beta_0 + \beta_1 \frac{1}{SE_{\hat\theta_k}}\)</span><span class="arithmatex">\(SE^{*}_{\text{SMD}} = \sqrt{\frac{n_1 + n_2}{n_1 n_2}}\)</span></div>'
---
# Egger's Test & Peters' Test

> **Chapter 9 · Publication Bias** · _AI-generated study companion to Harrer, Cuijpers, Furukawa & Ebert's *Doing Meta-Analysis with R* — not authoritative; trust the book._

<div class="ep-nav" markdown>

[← Funnel Plots & Small-Study Effects](../chapter-9/funnel-plots.md){ .md-button }

[Trim-and-Fill and PET-PEESE →](../chapter-9/trim-and-fill-pet-peese.md){ .md-button }

</div>

Eyeballing a funnel is subjective — there is no rule for "too asymmetric." **Egger's regression test** (Egger et al. 1997) makes the same judgement quantitative. Like the funnel, it detects **small-study effects, not publication bias itself** — a significant Egger's test says the funnel is asymmetric, and asymmetry has several possible causes. But it gives you a t-statistic and a p-value instead of a hunch.

## The formula

Egger's test is a simple linear regression:

$$\frac{\hat\theta_k}{SE_{\hat\theta_k}} = \beta_0 + \beta_1 \frac{1}{SE_{\hat\theta_k}}$$

- $\hat\theta_k$ — the observed effect size of study $k$.
- $SE_{\hat\theta_k}$ — its standard error.
- The **response** $\hat\theta_k / SE_{\hat\theta_k}$ is the effect divided by its standard error — i.e. a **z-score**. When $z \geq 1.96$ (or $\leq -1.96$) the effect is significant at $p<0.05$.
- The **predictor** $1 / SE_{\hat\theta_k}$ is the inverse standard error — the study's **precision**.
- $\beta_0$ — the **intercept**. This is the quantity of interest, *not* the slope.

The whole test lives in the intercept. In any regression the intercept is the expected response when the predictor is zero — here, the expected z-score of a study with **zero precision** (infinite standard error).

!!! note "Simplify"
    Why does the *intercept* measure asymmetry? A study with an enormous standard error has an enormous confidence interval, so it should be almost impossible for it to reach $|z| \geq 1.96$ — its expected z-score should sit around **zero**. So under no asymmetry, extrapolating the line to zero precision should give an intercept near 0. But if small, low-precision studies are over-represented by *big, significant* effects (the publication-bias pattern), those points carry high z-scores at low precision, dragging the fitted line's intercept **well away from zero**. A significant $\hat\beta_0$ therefore flags funnel asymmetry.

![Four panels showing how funnel-plot asymmetry tilts the Egger regression line and pushes its intercept away from zero.](eggers-1_sep.png){ .slide }
_Effect of funnel asymmetry on the Egger regression slope and intercept — *Doing Meta-Analysis with R* (Harrer et al.)._
{ .slide-cap }

## Worked example

On the ThirdWave data the regression gives $\hat\beta_0 = 4.11$, with $t = 4.68$, $p < 0.001$ — an intercept far from zero. That statistically confirms the asymmetry you saw in the funnel: there *are* small-study effects. It does **not** confirm they were caused by publication bias.

## In R

You can run it by hand, or with the `metabias` wrapper:

```r
# By hand: build z-scores (y) and precision (x), regress
library(tidyverse)
m.gen$data %>%
  mutate(y = TE / seTE, x = 1 / seTE) %>%   # y = z-score, x = precision
  lm(y ~ x, data = .) %>%
  summary()

# The convenient way — {meta}'s metabias, "linreg" = Egger's test
metabias(m.gen, method.bias = "linreg")
```
```text
## Linear regression test of funnel plot asymmetry
## Test result: t = 4.68, df = 16, p-value = 0.0003
## Bias estimate: 4.1111 (SE = 0.8790)
```

`dmetar::eggers.test(m.gen)` is a thin wrapper that formats the same numbers for reporting: intercept `4.111`, 95% CI `2.347–5.875`, `t = 4.677`, `p = 0.00025`.

!!! warning "SMDs inflate Egger's false positives"
    ThirdWave uses Hedges' $g$ (a standardized mean difference). Running Egger's test on SMDs can **manufacture** asymmetry (Pustejovsky & Rodgers 2019), because an SMD's standard error formula *contains the SMD itself* — so effect and standard error are artefactually correlated even with no bias. The fix is a modified standard error that drops the effect out:
    $$SE^{*}_{\text{SMD}} = \sqrt{\frac{n_1 + n_2}{n_1 n_2}}$$
    with $n_1, n_2$ the group sample sizes. Re-running with this corrected SE on ThirdWave still gives a significant result ($t=4.36$, $p=0.0005$) — the finding is robust. In current `{meta}`, `metabias(..., method.bias = "Pustejovsky")` applies this directly (you must first store group sizes in the object's `n.e` and `n.c`).

## Peters' test — for binary outcomes

The same effect–standard-error dependence afflicts binary effect sizes (log odds ratios, risk ratios, proportions), so Egger's test inflates false positives there too. **Peters' test** (Peters et al. 2006) is the binary-outcome alternative. It regresses the log-effect on the **inverse of the total sample size**:

$$\log\psi_k = \beta_0 + \beta_1 \frac{1}{n_k}$$

- $\log\psi_k$ — any log-transformed binary effect size (e.g. log odds ratio) for study $k$.
- $n_k$ — total sample size of study $k$.
- It is a **weighted** regression (weight based on each arm's event/non-event counts), and — crucially — asymmetry is judged by the **slope $\beta_1$**, not the intercept. A significant $\beta_1 \neq 0$ indicates asymmetry.

```r
# Peters' test on the binary-outcome meta-analysis m.bin (risk ratio)
metabias(m.bin, method.bias = "peters")
```
```text
## Test result: t = -0.08, df = 16, p-value = 0.9368
## predictor: inverse of total sample size
```

Here $t = -0.08$, $p = 0.94$ — **not** significant, so no funnel asymmetry in the Depression-and-Mortality data.

## The ≥10-studies rule

Both tests are **badly underpowered when studies are few** — they will miss real asymmetry. The standard recommendation (Sterne et al. 2011) is to only run an asymmetry test when $K \geq 10$. `metabias` enforces this: it throws an error below 10 studies. You *can* override with `k.min`, but the book advises against it — a "non-significant Egger's test" on 6 studies is meaningless, not reassuring.

!!! tip "▶ Verifying a meta-analysis"
    - **Egger's test on $<10$ studies.** If someone reports a p-value from `k.min`-forced Egger's on 6–8 trials, discount it — the test had no power. Most supplement meta-analyses are small, so this is the common failure.
    - **Egger's on SMDs without the correction.** If the outcome is Hedges' $g$/Cohen's $d$ and they used plain `linreg`, the asymmetry may be an artefact — ask for the Pustejovsky–Rodgers (`"Pustejovsky"`) re-run.
    - **Wrong test for the effect type.** Binary outcome (OR/RR) with Egger's `linreg` instead of Peters' `"peters"` → inflated false-positive risk. Match the test to the effect metric.
    - **"Significant Egger's = publication bias."** No — it means asymmetry. Cross-check against heterogeneity and risk-of-bias before attributing it to the file drawer. And a *non*-significant test never proves bias is absent.

Next: **trim-and-fill and PET-PEESE** — moving from *detecting* asymmetry to producing a bias-*corrected* effect estimate.


<div class="ep-nav" markdown>

[← Funnel Plots & Small-Study Effects](../chapter-9/funnel-plots.md){ .md-button }

[Trim-and-Fill and PET-PEESE →](../chapter-9/trim-and-fill-pet-peese.md){ .md-button }

</div>
