---
summary: '<p>The fixed-effect model asks you to believe that every study — different populations, different treatment intensities, different measures — is estimating the exact same…</p><span class="toc-summary__sub">Key ideas</span><p class="toc-summary__chips">random-effects model · varies from study to study · distribution · between-study error · sampling error · exchangeability</p><span class="toc-summary__sub">Key formulas</span><div class="toc-summary__math"><span class="arithmatex">\(\hat\theta_k = \mu + \zeta_k + \epsilon_k\)</span><span class="arithmatex">\(\hat\theta = \frac{\sum_{k=1}^{K} \hat\theta_k w_k^{*}}{\sum_{k=1}^{K} w_k^{*}}\)</span></div>'
---
# The Random-Effects Model

> **Chapter 4 · Pooling Effect Sizes** · _AI-generated study companion to Harrer, Cuijpers, Furukawa & Ebert's *Doing Meta-Analysis with R* — not authoritative; trust the book._

<div class="ep-nav" markdown>

[← The Fixed-Effect (Common-Effect) Model](../chapter-4/fixed-effect-model.md){ .md-button }

[Pooling in R: Pre-Calculated Effects & Mean Differences →](../chapter-4/pooling-pre-calculated-and-smd.md){ .md-button }

</div>

The fixed-effect model asks you to believe that every study — different populations, different treatment intensities, different measures — is estimating the *exact same* number. That is almost never true. The **random-effects model** drops that fiction: it assumes the true effect **varies from study to study**, so instead of one true effect $\theta$ there is a whole **distribution** of true effects, and our job is to estimate that distribution's **mean** $\mu$. This is the model you will see in the overwhelming majority of published meta-analyses, and the one you should treat as the default when auditing one.

## The model

Start where the fixed-effect model started — an observed effect is a true study effect plus sampling error — but now the true effect carries a subscript $k$ again, because each study has its *own* true effect:

$$\hat\theta_k = \theta_k + \epsilon_k$$

Then add the new idea: each study's true effect $\theta_k$ is itself a draw from a distribution of true effects with mean $\mu$, missing it by an amount $\zeta_k$:

$$\theta_k = \mu + \zeta_k$$

Substitute the second into the first and the random-effects model collapses to one line:

$$\hat\theta_k = \mu + \zeta_k + \epsilon_k$$

- $\mu$ — the **mean of the distribution of true effects**. *This* is what a random-effects meta-analysis estimates (not "the" true effect — there isn't one).
- $\zeta_k$ — **between-study error**: how far study $k$'s own true effect sits from the overall mean $\mu$. This is the genuinely new term.
- $\epsilon_k$ — **sampling error**, exactly as before.

What the formula is telling us: *an observed effect misses the overall mean for two reasons now — real between-study differences ($\zeta_k$) and chance ($\epsilon_k$).* A key condition is **exchangeability**: we assume we have no way of knowing, before seeing the data, which studies will have larger $\zeta_k$ — the between-study variation is treated as random, not systematic.

![The two-level structure: each study's observed effect (bottom) scatters around its own true effect, which in turn scatters around the overall mean μ.](rem_sep2.png){ .slide }
_Parameters of the random-effects model — Fig. 4.2, *Doing Meta-Analysis with R* (Harrer et al.)._
{ .slide-cap }

## The weights change

To pool, we still use inverse-variance weighting — but each study's variance now includes the between-study variance $\tau^2$ (**tau-squared**, the variance of the distribution of true effects) on top of its own sampling variance:

$$w_k^{*} = \frac{1}{s_k^2 + \tau^2}$$

$$\hat\theta = \frac{\sum_{k=1}^{K} \hat\theta_k w_k^{*}}{\sum_{k=1}^{K} w_k^{*}}$$

Adding $\tau^2$ to *every* denominator pulls the weights **closer together**: once you admit studies estimate different things, a huge study is no longer near-omniscient, so it stops dominating. That is why random-effects results give **relatively more weight to small studies** than the fixed-effect model does — a fact with real consequences for publication bias (Chapter 9).

!!! note "Simplify"
    You never compute $\tau^2$ by hand — an estimator does it. Two families:

    - **Closed-form** (one formula, instant): **DerSimonian–Laird** (`"DL"`) — the historical default, but *biased when studies are few and heterogeneity is high* (a very common situation). **Sidik–Jonkman** (`"SJ"`) — only good when $\tau^2$ is large.
    - **Iterative** (an algorithm searches for the best value): **REML** (`"REML"`, the `{metafor}` default), **Paule–Mandel** (`"PM"`), **Empirical Bayes** (`"EB"`).

    Practical rule of thumb from the book: **REML for continuous outcomes, Paule–Mandel for binary outcomes** (unless sample sizes vary wildly). When unsure, rerun with a different estimator and check whether your conclusion changes — usually it barely moves.

    Separately, the **Knapp–Hartung adjustment** changes how the *confidence interval* of $\hat\theta$ is built: it uses a $t$-distribution instead of a normal, widening the CI to account for the fact that $\tau^2$ is itself uncertain. It cuts false positives, especially with few studies, and is recommended by default.

## Worked example

The book pools the `ThirdWave` data (18 studies of "third-wave" psychotherapies on student stress, effect = Hedges' $g$) with REML + Knapp–Hartung. The key lines of output:

!!! example "Reading the output"
    - **Random-effects estimate:** $g \approx 0.58$, 95% CI $[0.38,\ 0.78]$, $p < 0.001$. The test statistic is a $t$ (not a $z$) — the tell-tale sign that Knapp–Hartung is on.
    - **Heterogeneity:** $\hat\tau^2 = 0.08$, CI $[0.03,\ 0.35]$ — the interval excludes 0, so real between-study variation is present and the random-effects model was the right call.
    - **Compare to fixed-effect:** the same data pooled fixed gives $g \approx 0.48$. The 0.10 gap between fixed and random is heterogeneity showing up in the bottom line.

## In R

```r
library(meta)
m.gen <- metagen(TE = TE,                    # column of pre-calculated effect sizes (Hedges' g)
                 seTE = seTE,                 # column of their standard errors
                 studlab = Author,            # study labels
                 data = ThirdWave,
                 sm = "SMD",                  # summary measure: label effects as SMDs
                 fixed = FALSE,               # don't report the fixed-effect model...
                 random = TRUE,               # ...report the random-effects model
                 method.tau = "REML",         # tau^2 estimator (REML: good for continuous outcomes)
                 method.random.ci = "HK",     # "HK" = apply the Knapp-Hartung adjustment
                 title = "Third Wave Psychotherapies")
summary(m.gen)
```
```text
##                         SMD           95%-CI    t  p-value
## Random effects model 0.5771 [0.3782; 0.7760] 6.12 < 0.0001
##
## Quantifying heterogeneity:
##  tau^2 = 0.0820 [0.0295; 0.3533]; I^2 = 62.6% [37.9%; 77.5%]
```

Two arguments carry the modelling decisions: `method.tau` picks the $\tau^2$ estimator, and `method.random.ci = "HK"` turns on Knapp–Hartung. The pooled effect is stored in `m.gen$TE.random` (and the fixed-effect value is always computed too, in `m.gen$TE.fixed`). To test how sensitive the result is to the estimator, `update(m.gen, method.tau = "PM")` re-runs everything with Paule–Mandel — here it nudges $\tau^2$ from 0.08 to 0.11 but leaves the pooled effect essentially unchanged.

!!! tip "▶ Verifying a meta-analysis"
    - **Is random-effects the model?** For real-world evidence it should be the default. A fixed-effect result on heterogeneous studies understates uncertainty — ask for the random-effects version and compare.
    - **Which $\tau^2$ estimator, and does it fit the data?** Expect REML for continuous, Paule–Mandel for binary. Plain **DerSimonian–Laird with few studies and high heterogeneity is biased** — if that combination is present, flag it and ask for a re-run under REML/PM.
    - **Knapp–Hartung on?** If the pooled test reports a $t$-statistic, yes; if a $z$, no. With a small number of studies, *absence* of Knapp–Hartung inflates false positives — challenge a "significant" pooled effect from ~5–10 studies that used normal-based CIs.
    - **Is $\tau^2$ even estimable?** With very few studies (say $k < 10$) $\tau^2$ has a wide CI and is often pinned near 0 spuriously. Don't let a small-$k$ "$\tau^2 = 0$" be sold as "no heterogeneity" (see Chapter 5).
    - **Small-study leverage.** Random-effects deliberately up-weights small studies. If small studies are also the biased ones, the pooled effect inherits that bias — always pair a random-effects result with a publication-bias check (Chapter 9).

Next: how we actually *run* these pools in R across the different effect-size formats — starting with pre-calculated effects and mean differences.


<div class="ep-nav" markdown>

[← The Fixed-Effect (Common-Effect) Model](../chapter-4/fixed-effect-model.md){ .md-button }

[Pooling in R: Pre-Calculated Effects & Mean Differences →](../chapter-4/pooling-pre-calculated-and-smd.md){ .md-button }

</div>
