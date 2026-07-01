---
summary: '<p>The last effect-size family shares one recurring trick: the raw metric is statistically awkward to pool directly, so meta transforms it into a better-behaved scale, po…</p><span class="toc-summary__sub">Key ideas</span><p class="toc-summary__chips">untransformed · sm = &quot;MRAW&quot; · sm = &quot;MLN&quot; · logit transformation · arcsine · no per-study weights</p>'
---
# Pooling Correlations, Means & Proportions

> **Chapter 4 · Pooling Effect Sizes** · _AI-generated study companion to Harrer, Cuijpers, Furukawa & Ebert's *Doing Meta-Analysis with R* — not authoritative; trust the book._

<div class="ep-nav" markdown>

[← Pooling Binary Outcomes (RR, OR, IRR)](../chapter-4/pooling-binary-outcomes.md){ .md-button }

[Why Between-Study Heterogeneity Matters →](../chapter-5/why-heterogeneity-matters.md){ .md-button }

</div>

The last effect-size family shares one recurring trick: the raw metric is **statistically awkward to pool directly**, so `{meta}` transforms it into a better-behaved scale, pools *there*, and back-transforms the result for you to read. Correlations, single-group means, and proportions each get their own function — `metacor`, `metamean`, `metaprop` — but the pattern to audit is always the same: *what transform was used, and was the final number converted back?*

## Correlations: `metacor`

A Pearson correlation $r$ is bounded at $\pm 1$, so its sampling distribution gets badly skewed near the extremes — you cannot just inverse-variance-average raw $r$ values. The fix is **Fisher's $z$ transformation**, which stretches $r$ onto an unbounded, roughly-normal scale before pooling; the pooled $z$ is then converted back to an $r$ for interpretation. `metacor` does both steps automatically — you feed it the **untransformed** correlations. It takes just two function-specific arguments: `cor` (the correlation) and `n` (the study's sample size).

```r
m.cor <- metacor(cor = cor,          # raw Pearson r per study (NOT pre-transformed)
                 n = n,              # sample size, used to weight
                 studlab = author,
                 data = HealthWellbeing,
                 fixed = FALSE, random = TRUE,
                 method.tau = "REML",
                 method.random.ci = "HK",
                 title = "Health and Wellbeing")
summary(m.cor)
```
```text
##                         COR           95%-CI     t  p-value
## Random effects model 0.3632 [0.3092; 0.4148] 12.81 < 0.0001
##  tau^2 = 0.0241 [0.0141; 0.0436]; I^2 = 99.8% [99.8%; 99.8%]
##
## Details on meta-analytical method:
## - Fisher's z transformation of correlations
```

Pooled $r = 0.36$ — a moderate health–well-being association. The output already shows `COR` on the original scale; only the last details line reveals that Fisher's $z$ did the actual work under the hood. (Note the eye-watering $I^2 = 99.8\%$ — with huge samples even tiny between-study differences register as enormous heterogeneity; a lesson for later chapters.)

## Means: `metamean`

Sometimes you want the pooled value of a *single-group* quantity — an average score, not a between-group difference. `metamean` does this with generic inverse-variance pooling. Its arguments are `n`, `mean`, `sd`, plus `sm`, which chooses the scale: **`sm = "MRAW"`** pools the raw means, **`sm = "MLN"`** pools log-transformed means. Unlike ratios, means usually need *no* transform — reach for `"MLN"` only for a non-negative quantity with values near zero.

```r
m.mean <- metamean(n = n, mean = mean, sd = sd,
                   studlab = author,
                   data = BdiScores,
                   sm = "MRAW",           # pool raw means (no transform)
                   fixed = FALSE, random = TRUE,
                   method.tau = "REML", method.random.ci = "HK",
                   title = "BDI-II Scores")
summary(m.mean)
```
```text
##                         mean             95%-CI
## Random effects model 31.1221 [29.6656; 32.5786]
##  tau^2 = 1.0937 [0.0603; 12.9913]; I^2 = 64.3% [13.8%; 85.2%]
```

The pooled Beck Depression Inventory score across 6 samples is $m = 31.1$. The $\tau^2$ CI (0.06–12.99) excludes zero, so the baseline severity genuinely varies between trials.

## Proportions: `metaprop`

Proportions live in $[0,1]$ and cluster near the boundaries when events are rare or near-universal, which again breaks naive averaging. The standard remedy is the **logit transformation** (`sm = "PLOGIT"`, the default and recommended choice); an **arcsine** transform is another option. `metaprop` takes `event`, `n`, `sm`, and `method`.

There is one genuine subtlety. With logit-transformed proportions, `metaprop`'s *default* pooling engine is **not** inverse-variance — it fits a **generalized linear mixed-effects model (GLMM)**: a random-intercept logistic regression whose intercept is the pooled effect $\mu$ and whose random term plays the role of $\zeta_k$.

!!! note "Simplify"
    A meta-analysis *is* a mixed-effects regression with only an intercept: $y_i = \beta_0 + u_i + \epsilon_i$, where $\beta_0$ is the overall effect $\mu$, $u_i$ is the between-study wobble $\zeta_k$, and $\epsilon_i$ is sampling error $\epsilon_k$. The GLMM route just fits that model with a logistic link instead of averaging log-odds by hand — better suited to proportion data, at three costs: (1) **no per-study weights** in the output, (2) $\tau^2$ can only be estimated by `"ML"`, and (3) **no confidence interval around $\tau^2$**. If you need those, switch to `method = "Inverse"`.

```r
m.prop <- metaprop(event = event, n = n,
                   studlab = author,
                   data = OpioidMisuse,
                   method = "GLMM",       # random-intercept logistic regression
                   sm = "PLOGIT",         # logit-transformed proportions
                   fixed = FALSE, random = TRUE,
                   method.random.ci = "HK",
                   title = "Opioid Misuse")
summary(m.prop)
```
```text
##                      proportion           95%-CI
## Random effects model     0.0944 [0.0836; 0.1066]
##  tau^2 = 0.0558; tau = 0.2362; I^2 = 98.3% [97.9%; 98.7%]
```

The pooled 12-month prevalence of opioid misuse is **9.4%** (95% CI 8.4–10.7%), back-transformed from logit for you. As promised, there are no per-study weights, and $\tau^2 = 0.056$ arrives with no CI — the GLMM's signature.

!!! tip "▶ Verifying a meta-analysis"
    - **Was the right transform applied — and undone?** Correlations should be pooled on Fisher's $z$, proportions on logit (or arcsine). A pool of *raw* $r$ or *raw* proportions is a methods error; and a headline number still stuck on the transformed scale (a "pooled effect" of, say, $-2.3$ for a proportion) means someone forgot to back-transform.
    - **Proportion pooling engine.** GLMM is the advocated default for proportions; if a review used inverse-variance on raw proportions, question it. Conversely, if the report needs per-study weights or a $\tau^2$ CI and used the GLMM, note that those simply aren't available under GLMM — not that they were hidden.
    - **Mean vs mean *difference*.** `metamean` pools a single-group average, not a treatment effect. If a "supplement works" claim rests on a pooled *mean* (e.g. average post-treatment score) with no control comparison, that is not evidence of effect — flag the missing counterfactual.
    - **Absurd $I^2$ with huge samples.** As in `metacor`'s 99.8%, very large $n$ inflates $I^2$; don't read a near-100% $I^2$ as "the studies wildly disagree" without checking the actual spread of effects (Chapter 5).
    - **`sm = "MLN"` / log-means back-transformed?** If means were log-pooled, confirm the reported value is exponentiated back to the original units.

That closes the tour of `{meta}`'s pooling functions — you can now read any Chapter 4 analysis and name its model, its estimator, its transform, and its failure modes. Next chapter: quantifying and interrogating the heterogeneity these pools kept surfacing.


<div class="ep-nav" markdown>

[← Pooling Binary Outcomes (RR, OR, IRR)](../chapter-4/pooling-binary-outcomes.md){ .md-button }

[Why Between-Study Heterogeneity Matters →](../chapter-5/why-heterogeneity-matters.md){ .md-button }

</div>
