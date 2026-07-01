---
summary: '<p>Binary outcomes — did the patient die, relapse, have the event, or not — are the bread and butter of clinical meta-analysis, and they come with a wrinkle the continuou…</p><span class="toc-summary__sub">Key ideas</span><p class="toc-summary__chips">sparse data · metabin · Mantel–Haenszel · sample-size (Bakbergenuly) method · zero events in an arm · continuity correction</p><span class="toc-summary__sub">Key formula</span><div class="toc-summary__math"><span class="arithmatex">\(w_k = \frac{(a_k + b_k)\, c_k}{n_k} \quad \text{(risk ratio)} \qquad w_k = \frac{b_k c_k}{n_k} \quad \text{(odds ratio)}\)</span></div>'
---
# Pooling Binary Outcomes (RR, OR, IRR)

> **Chapter 4 · Pooling Effect Sizes** · _AI-generated study companion to Harrer, Cuijpers, Furukawa & Ebert's *Doing Meta-Analysis with R* — not authoritative; trust the book._

<div class="ep-nav" markdown>

[← Pooling in R: Pre-Calculated Effects & Mean Differences](../chapter-4/pooling-pre-calculated-and-smd.md){ .md-button }

[Pooling Correlations, Means & Proportions →](../chapter-4/pooling-correlations-means-proportions.md){ .md-button }

</div>

Binary outcomes — did the patient die, relapse, have the event, or not — are the bread and butter of clinical meta-analysis, and they come with a wrinkle the continuous case does not have. You *can* pool risk ratios and odds ratios with the generic inverse-variance method from the last lesson: log-transform each study's ratio, take its standard error, weight by $1/s_k^2$. But with **sparse data** — few events, or small arms — that standard error is a poor estimate of the study's real precision, and the pooled result gets distorted. That is why `{meta}`'s binary function, **`metabin`**, defaults to a different weighting scheme built directly from the raw 2×2 event counts.

## The formula — Mantel–Haenszel weights

The **Mantel–Haenszel** method computes each study's fixed-effect weight from the cells of its 2×2 table (with $a_k$ = events in treatment, $b_k$ = non-events in treatment, $c_k$ = events in control, $d_k$ = non-events in control, $n_k$ = total):

$$w_k = \frac{(a_k + b_k)\, c_k}{n_k} \quad \text{(risk ratio)} \qquad w_k = \frac{b_k c_k}{n_k} \quad \text{(odds ratio)}$$

The point is that these weights are functions of the *counts*, not of a computed log-ratio and its (fragile) standard error — so they stay well-behaved when events are rare. A second option, the **Peto** method, is inverse-variance-based but uses a special "Peto odds ratio" driven by the observed-minus-expected events $O_k - E_k$; it is OR-only and trustworthy just when arms are balanced, events are rare (<1%), and the effect is not large. A third, the **sample-size (Bakbergenuly) method**, weights purely by arm sizes.

!!! note "Simplify"
    Mantel–Haenszel is the safe default (Cochrane's recommendation) for pooling raw binary counts. Peto is a niche tool for rare, balanced, small-effect OR data. Crucially, **all of this only governs the fixed-effect weights.** The moment you ask for a random-effects model, `{meta}` reverts to the generic inverse-variance machinery with $\tau^2$ from the last two lessons — Mantel–Haenszel just sets the *common-effect* estimate alongside it.

## The zero-cell problem

If a study has **zero events in an arm**, a ratio or its log is undefined. The historical fix is a **continuity correction** — add 0.5 to the offending cell — and `metabin` does this by default. But continuity corrections can bias the result, and Mantel–Haenszel only truly needs one when a cell is zero in *every* study (rare). So the book's advice: prefer the **exact** Mantel–Haenszel method with **no** correction by setting `MH.exact = TRUE`.

!!! warning "OR is not RR"
    An odds ratio and a risk ratio answer different questions and diverge as the event gets common. `metabin` will happily give you either via `sm`; don't let a report quote an OR of 2.3 as if it meant "the risk doubled." Check which `sm` was used.

## In R

The book pools `DepressionMortality` (18 studies; does depression raise all-cause mortality?) as a **risk ratio**, random-effects, Paule–Mandel $\tau^2$ (the book's default for binary data), exact Mantel–Haenszel:

```r
m.bin <- metabin(event.e = event.e, n.e = n.e,   # events / total, treatment arm
                 event.c = event.c, n.c = n.c,   # events / total, control arm
                 studlab = author,
                 data = DepressionMortality,
                 sm = "RR",                # summary measure: risk ratio ("OR" for odds ratio)
                 method = "MH",            # Mantel-Haenszel weighting (fixed-effect)
                 MH.exact = TRUE,          # no continuity correction
                 fixed = TRUE, random = TRUE,
                 method.tau = "PM",        # Paule-Mandel (recommended for binary)
                 method.random.ci = "HK",
                 title = "Depression and Mortality")
summary(m.bin)
```
```text
##                          RR           95%-CI   z|t  p-value
## Common effect model  2.0634 [1.8909; 2.2516] 16.26 < 0.0001
## Random effects model 2.0217 [1.5786; 2.5892]  6.00 < 0.0001
##
## Quantifying heterogeneity:
##  tau^2 = 0.1865 [0.0739; 0.5568]; I^2 = 77.2% [64.3%; 85.4%]
##
## Details on meta-analytical method:
## - Mantel-Haenszel method (common effect model)
## - Inverse variance method (random effects model)
## - Paule-Mandel estimator for tau^2
```

Random-effects $\text{RR} = 2.02$ (95% CI 1.58–2.59): depression roughly doubles mortality risk. Note the details section confirms two engines — **Mantel–Haenszel for the common-effect model, inverse-variance for the random-effects model** — exactly the split the Simplify box warned about. Heterogeneity is high ($I^2 = 77\%$, $\tau^2$ CI excludes zero).

**Log-scale gotcha when you pull values out directly.** `metabin` pools on the log scale and only back-transforms for the printed summary. So `m.bin$TE.random` is a *log* risk ratio — you must exponentiate it yourself:

```r
m.bin_update <- update(m.bin, method.tau = "REML")  # sensitivity: swap estimator
exp(m.bin_update$TE.random)                          # ## [1] 2.02365  (back on RR scale)
```

Switching to odds ratios needs only `update(m.bin, sm = "OR")` (here OR = 2.29).

## Incidence rate ratios: `metainc`

When the denominator is **person-time** rather than a fixed sample (e.g. events per person-year), the effect is an **incidence rate ratio** and the function is **`metainc`**. Arguments mirror `metabin` but replace the count denominators with time at risk: `event.e`/`time.e`, `event.c`/`time.c`, and `sm = "IRR"`. It too defaults to Mantel–Haenszel, but — unlike `metabin` — applies **no** continuity correction by default (only when `method = "Inverse"`). The book's `EatingDisorderPrevention` example (5 studies) gives $\text{IRR} = 0.62$ — prevention cut the eating-disorder incidence by 38% — with $\tau^2$ estimated at 0.

!!! tip "▶ Verifying a meta-analysis"
    - **RR or OR — and is it interpreted correctly?** Confirm the `sm`. An OR read as a risk ratio overstates common-outcome effects. For a supplement→event pool, RR is usually the plainer story.
    - **How were zero cells handled?** A default 0.5 continuity correction on studies with zero events can bias the pool. Ask whether `MH.exact = TRUE` (no correction) was used; a correction is only defensible when a cell is zero across *all* studies.
    - **Mantel–Haenszel vs inverse-variance on sparse data.** If a rare-event binary pool used generic inverse-variance (or `metagen` on pre-computed log-ratios), challenge it — MH is the robust default; the SE-based weights are unreliable when events are few.
    - **Peto used outside its lane?** Peto is valid only for OR with balanced arms, rare events, and modest effects. Peto on a large-effect or imbalanced-arm dataset is a flag.
    - **Was pooling done on the log scale?** Any hand-extracted `$TE` value is a log ratio; a report that forgot to exponentiate will quote nonsensical ratios near zero. Sanity-check that the headline number matches the (back-transformed) summary.

Next: the remaining metrics — correlations, means, and proportions — where the twist is the *transformation* applied before pooling and undone for interpretation.


<div class="ep-nav" markdown>

[← Pooling in R: Pre-Calculated Effects & Mean Differences](../chapter-4/pooling-pre-calculated-and-smd.md){ .md-button }

[Pooling Correlations, Means & Proportions →](../chapter-4/pooling-correlations-means-proportions.md){ .md-button }

</div>
