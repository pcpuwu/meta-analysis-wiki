---
summary: '<p>Subgroup analysis (last chapter) asked a categorical question: does the effect differ between, say, low- and high-risk-of-bias studies? Meta-regression generalises tha…</p><span class="toc-summary__sub">Key ideas</span><p class="toc-summary__chips">Meta-regression · intercept · slope · observed effect size · covariate / predictor / moderator · sampling error</p><span class="toc-summary__sub">Key formulas</span><div class="toc-summary__math"><span class="arithmatex">\(\hat\theta_k = \theta + \beta x_k + \epsilon_k + \zeta_k\)</span><span class="arithmatex">\(R^2_* = 1 - \frac{\hat\tau^2_{\text{unexplained}}}{\hat\tau^2_{\text{total}}}\)</span></div>'
---
# The Meta-Regression Model

> **Chapter 8 · Meta-Regression** · _AI-generated study companion to Harrer, Cuijpers, Furukawa & Ebert's *Doing Meta-Analysis with R* — not authoritative; trust the book._

<div class="ep-nav" markdown>

[← Subgroup Analysis in R](../chapter-7/subgroup-analysis-in-r.md){ .md-button }

[Meta-Regression in R →](../chapter-8/meta-regression-in-r.md){ .md-button }

</div>

Subgroup analysis (last chapter) asked a *categorical* question: does the effect differ between, say, low- and high-risk-of-bias studies? **Meta-regression** generalises that to *continuous* questions — does the effect drift with the study's publication year, mean patient age, or supplement dose? Instead of sorting studies into bins, you fit a **line** through them, with each study as one data point. If the line has a real slope, a study-level characteristic is explaining part of why the effects disagree.

The twist that makes this "meta"-regression and not ordinary regression: the thing you are predicting — a study's effect size — is itself an *estimate* with a standard error. A tiny pilot RCT and a 2,000-patient trial both give you one dot, but you should not trust them equally. Meta-regression bakes that in by giving precise studies more pull on the line. And because you are working with a handful of studies rather than thousands of patients, the whole exercise is dangerously easy to over-read — a point the reviewer checklist returns to.

## The formula

Ordinary regression predicts person $i$'s outcome $y_i$ from a covariate $x_i$:

$$\hat{y}_i = \beta_0 + \beta_1 x_i$$

- $\beta_0$ — the **intercept**: predicted $y$ when $x = 0$.
- $\beta_1$ — the **slope** (regression coefficient): how much $\hat{y}$ moves per one-unit rise in $x$.

Meta-regression keeps that skeleton but swaps in a study's observed effect $\hat\theta_k$ as the thing being predicted, and adds two error terms:

$$\hat\theta_k = \theta + \beta x_k + \epsilon_k + \zeta_k$$

- $\hat\theta_k$ — the **observed effect size** of study $k$ (e.g. its Hedges' $g$ or log risk ratio).
- $\theta$ — the **intercept** (the book's name for $\beta_0$): predicted effect when the covariate $x_k = 0$.
- $\beta$ — the **slope** ($\beta_1$): change in predicted effect per one-unit change in the covariate $x_k$.
- $x_k$ — the study-level **covariate / predictor / moderator** (year, dose, mean age…), one value per study.
- $\epsilon_k$ — **sampling error**: study $k$'s finite sample lands it off its own true effect.
- $\zeta_k$ — **between-study error**: even the *true* effects vary, scattered around the line with variance $\tau^2$.

Notice which terms carry a subscript $k$ (they vary study to study: $x_k$, $\epsilon_k$, $\zeta_k$) and which don't ($\theta$ and $\beta$ are **fixed** — one value for the whole dataset). Because it mixes a **fixed** part ($\theta + \beta x_k$) with a **random** part ($\zeta_k$), this is a **mixed-effects model**. The fixed part distils the systematic pattern; the random part admits the studies still scatter around it.

A subgroup analysis is just this model with a 0/1 **dummy** covariate: set $x_k = D_g$ where $D_g=0$ for group A and $1$ for group B, and $\beta$ becomes the A-vs-B effect gap. Same machinery — one is a step, the other a ramp.

!!! note "Simplify"
    A plain random-effects meta-analysis is **this model with the slope switched off** ($\beta = 0$): it predicts the *same* pooled value $\hat\mu$ for every study. Meta-regression adds a slope so the prediction can tilt with $x$. The fit is found by **weighted least squares** — least squares, but each study's residual is weighted by its precision so low-standard-error studies pull harder on the line.

## How well does the line fit?

If the covariate truly explains disagreement, the true effects hug the line more tightly than they hugged the flat pooled mean — i.e. the **residual (unexplained) heterogeneity** $\hat\tau^2_{\text{unexplained}}$ shrinks. That shrinkage is summarised by an $R^2$ analog:

$$R^2_* = 1 - \frac{\hat\tau^2_{\text{unexplained}}}{\hat\tau^2_{\text{total}}}$$

- $\hat\tau^2_{\text{total}}$ — between-study heterogeneity from the plain random-effects model (slope off).
- $\hat\tau^2_{\text{unexplained}}$ — heterogeneity *left over* once the predictor is in (the mixed-effects model's residual $\tau^2$).
- $R^2_*$ — the **fraction of true-effect heterogeneity the predictor explains**. The asterisk flags that this is on *true effects*, not raw data points, so it differs slightly from textbook $R^2$.

Equivalently, $R^2_* = (\hat\tau^2_{\text{REM}} - \hat\tau^2_{\text{MEM}}) / \hat\tau^2_{\text{REM}}$ — the percent reduction in $\tau^2$ from the random-effects model (REM) to the mixed-effects model (MEM). To ask whether the slope itself is real, the book uses a **Wald-type test**: divide the estimate by its standard error, $z = \hat\beta / SE_{\hat\beta}$, and read a $p$-value off the normal (or, with the **Knapp–Hartung adjustment**, off a $t$-distribution, which is safer with few studies).

![Meta-regression with a continuous predictor and four studies: a sloped line is fitted so predicted effects sit close to the studies' true effects.](subgroups3_sep.png){ .slide }
_Meta-regression with a continuous predictor — Fig. 8.2, *Doing Meta-Analysis with R* (Harrer et al.)._
{ .slide-cap }

The line is chosen to minimise the weighted gap between predicted and true effects. A near-flat line means the covariate explains nothing ($R^2_* \approx 0$); a steep, well-supported line means it explains a lot — but with only four dots, "well-supported" is a strong claim to audit.

!!! tip "▶ Verifying a meta-analysis"
    - **Count the studies per predictor.** Borenstein's rule of thumb: meta-regression is shaky below $K = 10$ studies *per covariate*. A dose–response slope fit on 6 supplement RCTs is barely more than drawing a line through noise — treat $R^2_*$ and the slope's $p$ as suggestive, not confirmatory.
    - **A huge $R^2_*$ on real data is a warning, not a trophy.** With few studies you can "explain" most heterogeneity by chance. $R^2_* = 80\%$ from 8 trials should raise overfitting suspicion, not celebration.
    - **Was the predictor pre-specified?** If the covariate (e.g. "% male", "trial length") was chosen *after* seeing which one made effects line up, the $p$-value is not trustworthy. Ask whether it was named in the protocol.
    - **Precision-weighting present?** Meta-regression must down-weight imprecise studies. If every study were treated equally, a wobbly small trial could bend the whole slope — confirm the model used inverse-variance / weighted least squares, not plain OLS.

Next: running this in R with `metareg`, reading the coefficient table and $\tau^2$/$R^2_*$ off the output, and interpreting the bubble plot.


<div class="ep-nav" markdown>

[← Subgroup Analysis in R](../chapter-7/subgroup-analysis-in-r.md){ .md-button }

[Meta-Regression in R →](../chapter-8/meta-regression-in-r.md){ .md-button }

</div>
