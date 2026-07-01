---
summary: '<p>One predictor rarely tells the whole story. Suppose prestigious journals report bigger supplement effects — is that prestige, or just that prestigious journals publish…</p><span class="toc-summary__sub">Key ideas</span><p class="toc-summary__chips">quality · multiple meta-regression · control · slope per predictor · interaction · interaction term</p><span class="toc-summary__sub">Key formulas</span><div class="toc-summary__math"><span class="arithmatex">\(\hat\theta_k = \theta + \beta_1 x_{1k} + \dots + \beta_n x_{nk} + \epsilon_k + \zeta_k\)</span><span class="arithmatex">\(\hat\theta_k = \theta + \beta_1 x_{1k} + \beta_2 x_{2k} + \beta_3 x_{1k} x_{2k} + \epsilon_k + \zeta_k\)</span></div>'
---
# Multiple Meta-Regression, Interactions & Pitfalls

> **Chapter 8 · Meta-Regression** · _AI-generated study companion to Harrer, Cuijpers, Furukawa & Ebert's *Doing Meta-Analysis with R* — not authoritative; trust the book._

<div class="ep-nav" markdown>

[← Meta-Regression in R](../chapter-8/meta-regression-in-r.md){ .md-button }

[What Is Publication Bias? →](../chapter-9/what-is-publication-bias.md){ .md-button }

</div>

One predictor rarely tells the whole story. Suppose prestigious journals report bigger supplement effects — is that prestige, or just that prestigious journals publish higher-**quality** studies, and quality drives the effect? You cannot separate the two without putting **both** in the model at once. That is **multiple meta-regression**: two or more study-level predictors competing to explain the same heterogeneity, so each coefficient reads as "the effect of *this* predictor, holding the others fixed" — i.e. you can **control** for a confounder.

The catch, flagged hard by the book: with few studies and freedom to try many predictors, multiple meta-regression is a machine for false positives. So this lesson is half mechanics, half how not to fool yourself.

## The formula

Extend the single-predictor model by adding more slope terms:

$$\hat\theta_k = \theta + \beta_1 x_{1k} + \dots + \beta_n x_{nk} + \epsilon_k + \zeta_k$$

- $\theta$ — intercept (predicted effect when all predictors are 0).
- $\beta_1 \dots \beta_n$ — one **slope per predictor**; each is that predictor's effect with the others held constant.
- $x_{1k} \dots x_{nk}$ — the predictors' values for study $k$; $\epsilon_k,\ \zeta_k$ — sampling and between-study error, as before.

An **interaction** goes further: it lets one predictor's slope *depend on* another. Add a product term:

$$\hat\theta_k = \theta + \beta_1 x_{1k} + \beta_2 x_{2k} + \beta_3 x_{1k} x_{2k} + \epsilon_k + \zeta_k$$

- $\beta_3 x_{1k} x_{2k}$ — the **interaction term**: if $\beta_3 \neq 0$, the slope of $x_1$ changes across values of $x_2$.

![Interaction: the year-vs-effect slope is steep for high-quality studies but flat for low-quality ones.](metareg2_col_sep.png){ .slide }
_Interaction between publication year and study quality — *Doing Meta-Analysis with R* (Harrer et al.)._
{ .slide-cap }

The picture: effects rise with year, but *only* for high-quality studies — low-quality ones stay flat. One slope could not capture that; the interaction term can.

!!! note "Simplify"
    An interaction answers "**does the relationship change?**", not just "is there a relationship?". "Effects grew over time" is a main effect; "effects grew over time, but mainly in North American trials" is an interaction. Keep both lower-order predictors alongside their product — `{metafor}` does this for you.

## The overfitting trap

**Overfitting** is fitting the noise: a model that nails the studies you have but predicts new ones badly, having mistaken random scatter for signal.

![An overfitted model tracks every wiggle in the sample; a robust model captures only the underlying trend.](overfitting_col_sep.png){ .slide }
_Overfitted vs robust fit — Fig. 8.3, *Doing Meta-Analysis with R* (Harrer et al.)._
{ .slide-cap }

Meta-regression is *unusually* prone to it: few data points (studies, not patients); no held-out test set, since the meta-analysis already includes all the evidence; with heterogeneous effects almost *any* variable that differs between two divergent studies can look explanatory; and it is trivial to try predictor after predictor until one turns significant. The book's guardrails: keep predictors few (**parsimony**), pre-specify from theory, use Knapp–Hartung, and stress-test with permutation. A second hazard, **multi-collinearity** — two predictors so correlated ($r \geq 0.8$) the model can't tell them apart — makes coefficients swing wildly; check a correlation matrix first and drop or merge near-duplicates.

## In R: `{metafor}`'s `rma`

Multiple meta-regression moves to `{metafor}`, whose `rma` becomes a mixed-effects meta-regression once you add `mods`. On the simulated `MVRegressionData` (36 studies), the book builds **hierarchically** — the known predictor `quality` first, then `reputation` on top:

```r
library(metafor)
# method="ML": maximum likelihood, so models are comparable via anova().
# test="knha": Knapp-Hartung (t-based, robust with few studies).
m.qual <- rma(yi = yi, sei = sei, data = MVRegressionData,
              method = "ML", mods = ~ quality, test = "knha")

# Add reputation as a second predictor with "+"
m.qual.rep <- rma(yi = yi, sei = sei, data = MVRegressionData,
                  method = "ML", mods = ~ quality + reputation, test = "knha")
```
```text
## R^2 (amount of heterogeneity accounted for):            66.95%
## ...
##             estimate      se    tval    pval    ci.lb   ci.ub
## intrcpt       0.5005  0.1090  4.5927  <.0001   0.2788  0.7222  ***
## quality       0.0110  0.0151  0.7312  0.4698  -0.0197  0.0417
## reputation    0.0343  0.0075  4.5435  <.0001   0.0189  0.0496  ***
```

Reputation is significant even with quality in the model, and $R^2_*$ jumps to 66.95% — prestige is associated with bigger effects *independent* of quality (`quality` itself went non-significant once reputation entered: they overlap). To confirm the bigger model is genuinely better and not just more flexible, compare fits with `anova(m.qual, m.qual.rep)` (valid only because both used `"ML"`): a significant **likelihood-ratio test** ($\chi^2_1 = 19.11$, $p < 0.001$) plus a lower **AICc** (21.15 vs 37.73) confirm it. **AICc** rewards fit but *penalises* extra predictors — lower is better — the built-in overfitting brake.

Interactions use `*` in `mods` (e.g. `~ pubyear * continent`), auto-including both main effects plus their product. In the book's toy run the interaction is significant *and* $R^2_* = 100\%$ — the tell that the data was simulated; on real data, explaining *all* heterogeneity almost always means you overfit.

## The permutation test

Even with these checks, a $p$-value from few studies is fragile. A **permutation test** rebuilds robustness without a held-out set: shuffle the effect sizes against the predictors many times, refit, and count how often the shuffled test statistic matches or beats the real one — that frequency *is* the permutation $p$. If a predictor is real, shuffling should usually destroy it.

```r
# permutest(): recompute p-values by resampling. pval* is the permutation p.
permutest(m.qual.rep)
```
```text
##             estimate      se    tval   pval*    ci.lb   ci.ub
## reputation    0.0350  0.0076  4.5964  0.0010   0.0195  0.0505  ***
```

Reputation survives at $p_* = 0.001$ — robust. The book says run this **before reporting any meta-regression**. Caveat: with very small $K$ the permutation $p$ *cannot* dip below 0.05 (it needs $K > 4$), so a non-significant result on 5 studies may just mean underpowered, not null. Finally, with no prior hypotheses, `dmetar::multimodel.inference` fits *all* $2^n$ predictor combinations and ranks them by AICc to flag important predictors — but the book stresses this stays **exploratory**, not confirmatory.

!!! tip "▶ Verifying a meta-analysis"
    - **Predictors per study.** Each added predictor needs its own ~10 studies; a 4-predictor model on 30 supplement RCTs is fragile — demand a permutation test.
    - **Was it fished?** If predictors were added/dropped until something turned significant (step-wise or informal), the $p$-values are invalid. Ask for the pre-registered plan; a post-hoc model must be labelled exploratory.
    - **No permutation test = incomplete.** The book says always run `permutest`; a multiple meta-regression reported without it, especially with few studies, should be challenged.
    - **$R^2_* \to 100\%$ or wildly swinging coefficients** = overfitting and/or multi-collinearity. Check predictor correlations ($r \geq 0.8$) and whether AICc actually improved, not just $R^2_*$.
    - **"Controlling for" is only as good as the model.** A confounder unmeasured at study level can't be controlled — don't accept a causal read of one coefficient just because another was included.

This closes the meta-regression toolkit; next chapter turns to **publication bias** — whether the studies you're regressing are even a fair sample of what was run.


<div class="ep-nav" markdown>

[← Meta-Regression in R](../chapter-8/meta-regression-in-r.md){ .md-button }

[What Is Publication Bias? →](../chapter-9/what-is-publication-bias.md){ .md-button }

</div>
