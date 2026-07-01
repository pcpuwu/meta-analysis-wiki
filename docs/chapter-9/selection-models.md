---
summary: '<p>Every method so far attacks publication bias through a proxy — small-study asymmetry, or the skew of significant p-values.</p><span class="toc-summary__sub">Key ideas</span><p class="toc-summary__chips">Selection models · effect-size model · if there were no bias · weight function · if the selection function is right · step function</p><span class="toc-summary__sub">Key formula</span><div class="toc-summary__math"><span class="arithmatex">\(f^{*}(x_k) = \frac{w(p_k)\,f(x_k)}{\int w(p_k)\,f(x_k)\,dx_k}\)</span></div>'
---
# Selection Models

> **Chapter 9 · Publication Bias** · _AI-generated study companion to Harrer, Cuijpers, Furukawa & Ebert's *Doing Meta-Analysis with R* — not authoritative; trust the book._

<div class="ep-nav" markdown>

[← P-Curve](../chapter-9/p-curve.md){ .md-button }

[Which Method Should I Use? →](../chapter-9/which-pub-bias-method.md){ .md-button }

</div>

Every method so far attacks publication bias through a *proxy* — small-study asymmetry, or the skew of significant p-values. **Selection models** (Hedges & Vevea 1996; McShane, Böckenholt & Hansen 2016) do something more direct and more honest about their assumptions: they **write down the publication filter itself** as an explicit function, and then estimate what the pooled effect *would* be if that filter had not been applied. They are the general case — small-study methods and p-curve are effectively special selection models with the filter hard-coded.

## The idea

A selection model has two pieces. An **effect-size model** $f(x_k)$ — the ordinary random-effects model: observed effects normally distributed around $\mu$ with spread from sampling error and heterogeneity $\tau^2$, predicting how likely each effect value is **if there were no bias**. And a **weight function** $w(p_k)$ — the selection model proper, giving a study's probability of publication as a function of its p-value. Combine them into a bias-adjusted density:

$$f^{*}(x_k) = \frac{w(p_k)\,f(x_k)}{\int w(p_k)\,f(x_k)\,dx_k}$$

- $f(x_k)$ — the no-bias (random-effects) likelihood of study $k$'s effect.
- $w(p_k)$ — the selection weight: how likely a study with this p-value survives to publication.
- The denominator just renormalizes to a proper distribution.

!!! note "Simplify"
    Read it as: *observed density = true density × chance of being published, rescaled.* If you believe $w(p_k)$ (the filter), you can divide it back out and recover a corrected $\mu$. The whole method's validity rests on that "if" — the corrected effect is only right **if the selection function is right**, and the true selection process is always unknowable.

## Step-function selection models

The most tractable form makes $w(p_k)$ a **step function**: chop the p-value range $[0,1]$ at chosen **cut-points** $a_i$, and give every p-value in a segment the same **selection likelihood** $\omega_i$. For example, $\omega = 100\%$ for clearly significant results ($p < 0.025$), tapering down for larger p-values — encoding "significant results almost always get published; null results often don't."

![A step-function selection model: selection probability held constant within each p-value interval, dropping at the cut-points.](stepcurve-1.png){ .slide }
_Fig. 9.2 — selection model based on a step function — *Doing Meta-Analysis with R* (Harrer et al.)._
{ .slide-cap }

You fix the cut-points; the model **estimates** the $\omega_i$ from the data by maximum likelihood, jointly with corrected $\mu$ and $\tau^2$. The $\omega_i$ are reported as **relative** likelihoods: the first interval is the reference ($\omega_1 = 1$), so $\omega_2 = 0.5$ means studies in that band were half as likely to be published as significant ones. A **likelihood-ratio test (LRT)** checks whether the intervals differ at all (null: no selection, all $\omega$ equal) — but it is known to be **anti-conservative** (Hedges & Vevea 1996), so read it cautiously.

The catch is data hunger: each extra cut-point is another $\omega_i$ to estimate, and complex models "run out of studies" per bin. Rich multi-cutpoint models need $K \geq 100$ — far more than most meta-analyses have.

## The three-parameter model (works with small K)

The book's workhorse is the **three-parameter selection model** (McShane et al. 2016): a *single* cut-point at $a_1 = 0.025$ (one-sided $p=0.05$), splitting studies into significant vs not. Only three things are estimated — $\mu$, $\tau^2$, and $\omega_2$ (the relative publication likelihood of a *non*-significant result). One cut-point keeps it usable at $K = 15$–$20$.

```r
library(metafor)
# selmodel needs a metafor rma object, not a {meta} object
m.rma <- rma(yi = TE, sei = seTE, data = ThirdWave,
             slab = Author, method = "REML", test = "knha")

# Three-parameter step-function model, cut-point at p = 0.025
selmodel(m.rma, type = "stepfun", steps = 0.025)
```
```text
## Model Results:
## estimate      se    zval    pval   ci.lb   ci.ub
##   0.5893  0.1274  4.6260  <.0001  0.3396  0.8390  ***
## Test for Selection Model Parameters: LRT(df = 1) = 0.0337, p-val = 0.8544
## 0     < p <= 0.025  11  1.0000  (reference)
## 0.025 < p <= 1       7  1.1500   (omega_2)
```

The corrected effect is $g = 0.59$ — **essentially unchanged** from the original $g = 0.58$. The LRT is non-significant ($p = 0.85$), and $\omega_2 = 1.15$ says non-significant studies were, if anything, *slightly more* likely to be published — the opposite of publication bias. On this cut-point, no evidence of selection.

But the cut-point is a judgement call. Move it to $a_1 = 0.05$ (treating $0.05 < p < 0.10$ "trend-level" results as still publishable):

```r
selmodel(m.rma, type = "stepfun", steps = 0.05)
```
```text
## estimate 0.3661 ... pval 0.0370   *
## LRT(df = 1) = 3.9970, p-val = 0.0456
## 0.05 < p <= 1  3  0.1786  ***      (omega_2)
```

Now the story flips: corrected $g = 0.37$, LRT significant ($p = 0.046$), $\omega_2 = 0.18$ — clearly non-significant results were far less likely to be published. **Same data, different cut-point, opposite conclusion** — a vivid warning that the answer is only as good as the assumed filter.

## Fixed-weights models

To fit *complex* filters without huge $K$, you can **impose** the $\omega_i$ instead of estimating them — supplying pre-set weights via `delta` and asking only "what would $\mu$ be under this assumed selection?" Using Vevea & Woods (2005) moderate and severe templates on ThirdWave gives $g = 0.52$ and $g = 0.46$ respectively — both close to the original, suggesting robustness. But this is *purely* conditional: the estimate is valid **only if the imposed weights are correct**, which you cannot verify. (`selmodel` also offers continuous filters — half-normal, logistic, negative-exponential — via `type`.)

!!! tip "▶ Verifying a meta-analysis"
    - **One cut-point, one answer.** A three-parameter model at $p=0.025$ that says "no bias" is not the last word — ask for the $0.05$ cut-point (and others) as sensitivity checks. If the conclusion flips, the finding is fragile.
    - **LRT read as proof.** The selection LRT is anti-conservative; don't treat a significant (or non-significant) LRT as definitive. It is a hint, not a verdict.
    - **Complex model on few studies.** Multi-cutpoint estimated models need $K \geq 100$; on a 15-study supplement review they'll be unstable or won't converge. Fixed-weights models sidestep this only by *assuming* the filter — check whether the weights were justified or pulled from thin air.
    - **Assumed filter unexamined.** The corrected $\mu$ is valid *only if* $w(p_k)$ matches reality, which is unknowable. Treat every estimate as "the effect **if** this selection story holds," and confirm it's plausible for the field.
    - **`{metafor}` object required.** `selmodel` won't take a `{meta}` object — if the pipeline pooled with `metagen`, verify it re-fit via `rma` with matching settings (REML, Knapp–Hartung).

Next: **which method should I use?** — the honest synthesis, since these five approaches routinely disagree on the very same data.


<div class="ep-nav" markdown>

[← P-Curve](../chapter-9/p-curve.md){ .md-button }

[Which Method Should I Use? →](../chapter-9/which-pub-bias-method.md){ .md-button }

</div>
