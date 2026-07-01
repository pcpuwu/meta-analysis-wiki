---
summary: '<p>The conversions in the previous lesson all started from something concrete — means, group sizes, a test statistic with its degrees of freedom.</p><span class="toc-summary__sub">Key ideas</span><p class="toc-summary__chips">precision · dmetar · Altman and Bland (2011) · difference · ratio · log-transformed</p>'
---
# From p-Values and χ² Tests

> **Chapter 17 · Effect Size Calculation & Conversion** · _AI-generated study companion to Harrer, Cuijpers, Furukawa & Ebert's *Doing Meta-Analysis with R* — not authoritative; trust the book._

<div class="ep-nav" markdown>

[← From Means, Regression Coefficients, Correlations, ANOVA & t-Tests](../chapter-17/from-means-and-tests.md){ .md-button }

[Number Needed to Treat & Multi-Arm Studies →](../chapter-17/nnt-and-multi-arm.md){ .md-button }

</div>

The conversions in the previous lesson all started from something concrete — means, group sizes, a test statistic with its degrees of freedom. This lesson covers the two thinnest inputs a study can give you, and they are the ones to treat with the most suspicion. Sometimes a paper reports **only** an effect size (say Cohen's $d = 0.71$) and its **$p$-value**, with no standard error, no CI, no group SDs. Other times a categorical outcome is reported only as a **$\chi^2$ statistic**. To pool either, you need a measure of **precision** — the standard error — and you have to *back it out* of the $p$-value or the $\chi^2$. This is recoverable, but every step leans on assumptions, so it is where an auditor should slow down.

For a supplement pipeline this matters because the studies that report *only* a $p$-value are disproportionately the old, small, or selectively-reported ones — exactly the studies whose weight you most want to get right.

## Recovering the SE from a p-value

The book's tool is `se.from.p`, from **{dmetar}**, implementing the formulas of **Altman and Bland (2011)**. The book does not print the algebra (it points to the Altman–Bland paper), so I won't invent a formula — what matters for verification is *what the function needs and returns*. You supply the effect size, its $p$-value, and the total sample size $N$, and tell it whether the effect is a **difference** (an SMD) or a **ratio** (a risk or odds ratio). It returns the standard error (and SD and CI).

- *Inputs:* the effect size value, `p`, `N`, and `effect.size.type`. The sample size is what converts a bare $p$ into a precision — a given $p$ implies a *larger* SE in a small study than in a big one.
- *When to use:* only when nothing richer (means, SDs, a CI, a test statistic with df) is available. Prefer any of those over back-computing from a $p$.

For **ratio** effect sizes the function also returns the **log-transformed** effect and log-SE, because those — not the raw ratio — are what `metagen` needs to pool (odds and risk ratios are pooled on the log scale).

!!! warning "A rounded p-value is a lossy input"
    Papers report "$p < 0.05$" or "$p = 0.01$" far more often than "$p = 0.013$." Back-computing an SE from a *threshold* ("$< 0.05$") or a heavily rounded $p$ propagates that coarseness straight into the weight. `se.from.p` will happily accept $p = 0.05$ and hand back a precise-looking SE that is really only good to one significant figure. Treat any SE derived this way as approximate, and never derive one from an inequality.

## Converting a χ² statistic

For a **$2\times2$** categorical outcome reported as a $\chi^2$ (with **1 degree of freedom** — e.g. $\chi^2_1 = 8.7$), `esc_chisq` converts it to a **Cox odds ratio** and its standard error. Again the book gives the function, not the closed form, so trace results to the function rather than a hand formula.

- *Inputs:* the $\chi^2$ value, the **total** sample size (`totaln`), and `es.type = "cox.or"`. The df-of-1 assumption is load-bearing: the conversion is for a single $2\times2$ table, not an omnibus $\chi^2$ across many categories.

## Worked example

!!! example "d + p → standard error"
    A study of $N = 71$ participants reports $d = 0.71$ with $p = 0.013$ and nothing else. `se.from.p(0.71, p = 0.013, N = 71, effect.size.type = "difference")` returns a standard error of $0.286$ (95% CI $[0.149,\ 1.270]$). That SE is now poolable in `metagen`. Notice how wide the interval is — a single small study reporting only a $p$ carries little weight, which is the honest result.

!!! example "χ² → Cox odds ratio"
    `esc_chisq(chisq = 7.9, totaln = 100, es.type = "cox.or")` returns an effect size (Cox OR) of $2.6287$ with SE $0.3440$ — a single $2\times2$ table's association turned into a poolable log-scale effect.

## In R

```r
library(dmetar)

# 17.6  effect size + p-value -> standard error (a "difference"/SMD here)
se.from.p(0.71,
          p = 0.013,
          N = 71,                          # total sample size drives the precision
          effect.size.type = "difference") # "ratio" for risk/odds ratios

# For a ratio effect, the same call also returns log-effect and log-SE:
library(magrittr)
se.from.p(0.91, p = 0.38, N = 200,
          effect.size.type = "ratio") %>% t()

library(esc)
# 17.7  chi-squared (df = 1, one 2x2 table) -> Cox odds ratio
esc_chisq(chisq = 7.9,
          totaln = 100,
          es.type = "cox.or")
```

```text
##   EffectSize StandardError StandardDeviation  LLCI  ULCI
## 1       0.71         0.286             2.410 0.149 1.270
```

Read off `StandardError` for the difference case; for the ratio case read `logEffectSize` and `logStandardError` (the columns `metagen` expects for OR/RR pooling). `esc_chisq` prints the usual {esc} block — take Effect Size and Standard Error.

!!! tip "▶ Verifying a meta-analysis"
    - **SE from a threshold or rounded $p$.** If a study entered the pool with an SE derived from "$p < 0.05$" or a one-decimal $p$, flag it — the weight is only as precise as the reported $p$, and an inequality should never have yielded a point SE at all.
    - **Missing $N$ or wrong $N$.** The $p$→SE conversion needs the sample size; feeding a per-group $n$ where the total $N$ was expected (or vice-versa) mis-scales every weight. Confirm which $N$ went in.
    - **Ratio effects not logged.** A risk or odds ratio must be pooled on the **log** scale. If a $p$-derived OR was passed to `metagen` as a raw ratio with a raw-scale SE, the pooling is wrong — check that `logEffectSize`/`logStandardError` were used.
    - **$\chi^2$ with df > 1.** `esc_chisq` assumes a single $2\times2$ table (df = 1). An omnibus $\chi^2$ across several categories converted as if df = 1 is invalid — verify the source was a $2\times2$.
    - **Direction still has to be set.** Like $F$, a $\chi^2$ is unsigned; the conversion can't tell which arm did better. Confirm the resulting OR points the way the study's counts actually do.
    - **Over-reliance on the thinnest studies.** If a noticeable share of the pool's weight comes from $p$-recovered SEs, the meta-analysis rests on reconstructed precision — note it as a fragility, and run a sensitivity analysis dropping those studies.

Next: turning a pooled effect into a **number needed to treat**, and pooling **multi-arm** trials without double-counting a shared control group.


<div class="ep-nav" markdown>

[← From Means, Regression Coefficients, Correlations, ANOVA & t-Tests](../chapter-17/from-means-and-tests.md){ .md-button }

[Number Needed to Treat & Multi-Arm Studies →](../chapter-17/nnt-and-multi-arm.md){ .md-button }

</div>
