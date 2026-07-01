---
summary: '<p>The two previous lessons gave you the models; this one gives you the machine. In meta, every meta-analysis — whatever the effect metric — runs through a function with…</p><span class="toc-summary__sub">Key ideas</span><p class="toc-summary__chips">pre-calculated · metagen · metacont · summary measure · update() · binary</p>'
---
# Pooling in R: Pre-Calculated Effects & Mean Differences

> **Chapter 4 · Pooling Effect Sizes** · _AI-generated study companion to Harrer, Cuijpers, Furukawa & Ebert's *Doing Meta-Analysis with R* — not authoritative; trust the book._

<div class="ep-nav" markdown>

[← The Random-Effects Model](../chapter-4/random-effects-model.md){ .md-button }

[Pooling Binary Outcomes (RR, OR, IRR) →](../chapter-4/pooling-binary-outcomes.md){ .md-button }

</div>

The two previous lessons gave you the *models*; this one gives you the *machine*. In `{meta}`, every meta-analysis — whatever the effect metric — runs through a function with the same skeleton, so once you can read one call you can audit them all. The single most important fork happens before you write any code: is your effect-size data **pre-calculated** (each study already reduced to an effect size `TE` and its standard error `seTE`) or **raw** (you still hold the group means, SDs and sample sizes)? Pre-calculated data goes into **`metagen`** (*gen*eric inverse-variance); raw two-group continuous data goes into **`metacont`**. Same math underneath, different front door.

![The {meta} decision tree: split raw vs pre-calculated data first, then pick the function for your effect-size type.](meta_flow_sep.png){ .slide }
_Conceptual overview of the {meta} functions — Fig. 4.3, *Doing Meta-Analysis with R* (Harrer et al.)._
{ .slide-cap }

## The six core arguments

Whatever function you call, the same six arguments carry the modelling decisions — memorise these and reading any `{meta}` call becomes mechanical:

- **`studlab`** — the column of study labels (so the forest plot and weight table are readable).
- **`sm`** — the **summary measure**, i.e. the effect-size code (`"SMD"`, `"MD"`, `"RR"`, `"OR"`, `"COR"`, …). For pre-calculated data it only *labels* the output; for raw data it decides what gets computed.
- **`fixed`** — `TRUE`/`FALSE`: report the fixed-effect (common-effect) model?
- **`random`** — `TRUE`/`FALSE`: report the random-effects model? (Both can be `TRUE`.)
- **`method.tau`** — the $\tau^2$ estimator (`"REML"`, `"PM"`, `"DL"`, …).
- **`method.random.ci`** — set to `"HK"` to turn on the Knapp–Hartung adjustment for the random-effects confidence interval.
- **`data`** — the data frame. (`title` is optional, just a label.)

## Pre-calculated effects: `metagen`

The book pools the `ThirdWave` data (18 studies of "third-wave" psychotherapies on student stress; effect = Hedges' $g$ in column `TE`, its standard error in `seTE`):

```r
library(meta)
m.gen <- metagen(TE = TE,                  # column of pre-calculated effect sizes
                 seTE = seTE,              # column of their standard errors
                 studlab = Author,
                 data = ThirdWave,
                 sm = "SMD",               # just labels effects as SMDs here
                 fixed = FALSE,            # skip the fixed-effect model
                 random = TRUE,            # report random-effects
                 method.tau = "REML",      # tau^2 estimator (REML: good for continuous)
                 method.random.ci = "HK",  # Knapp-Hartung CI adjustment
                 title = "Third Wave Psychotherapies")
summary(m.gen)
```
```text
## Number of studies combined: k = 18
##
##                         SMD           95%-CI    t  p-value
## Random effects model 0.5771 [0.3782; 0.7760] 6.12 < 0.0001
##
## Quantifying heterogeneity:
##  tau^2 = 0.0820 [0.0295; 0.3533]; tau = 0.2863 [0.1717; 0.5944];
##  I^2 = 62.6% [37.9%; 77.5%]; H = 1.64 [1.27; 2.11]
```

Read it top to bottom. `k = 18` studies combined. The pooled $g \approx 0.58$ (95% CI 0.38–0.78). The test statistic is a **`t`**, not a `z` — the tell-tale that Knapp–Hartung is on. Then heterogeneity: $\hat\tau^2 = 0.08$ with a CI that excludes zero, so real between-study variation is present and random-effects was the right call. A `%W(random)` weight column (shown per study) tells you who is driving the estimate.

You can pull any result out by name. The pooled effect is `m.gen$TE.random`; the fixed-effect value is always computed internally too, in `m.gen$TE.fixed` (here $\approx 0.48$ — a 0.10 gap that *is* the heterogeneity showing up in the bottom line). To sensitivity-test the $\tau^2$ estimator without retyping the whole call, use **`update()`**:

```r
m.gen_update <- update(m.gen, method.tau = "PM")  # swap REML -> Paule-Mandel
m.gen_update$tau2                                  # ## [1] 0.1104957
```

The pooled effect barely moves (0.577 → 0.587); $\tau^2$ nudges up. That is exactly the robustness check a reviewer wants to see.

## Raw means: `metacont`

When you hold the raw ingredients — group sizes, means, SDs — use `metacont`. The book pools `SuicidePrevention` (9 studies) this way:

```r
m.cont <- metacont(n.e = n.e, mean.e = mean.e, sd.e = sd.e,   # treatment arm
                   n.c = n.c, mean.c = mean.c, sd.c = sd.c,   # control arm
                   studlab = author,
                   data = SuicidePrevention,
                   sm = "SMD",              # standardized mean difference...
                   method.smd = "Hedges",   # ...with small-sample (Hedges' g) correction
                   fixed = FALSE, random = TRUE,
                   method.tau = "REML", method.random.ci = "HK")
```
```text
##                          SMD             95%-CI     t p-value
## Random effects model -0.2304 [-0.3734; -0.0874] -3.71  0.0059
##  tau^2 = 0.0044 [0.0000; 0.0924]; I^2 = 7.4% [0.0%; 67.4%]
```

Pooled $g = -0.23$ (the negative sign is *favourable* here — less suicidal ideation in treatment). The output layout is deliberately identical to `metagen`'s, so you read it the same way. The `sm` argument now genuinely matters: `sm = "MD"` would pool the **raw** (unstandardized) mean difference in the studies' original units, while `sm = "SMD"` standardizes. And `method.smd = "Hedges"` (default, recommended) applies the small-sample correction — `"Cohen"` skips it, `"Glass"` standardizes by the control SD only.

!!! note "Simplify"
    `metagen` = "effects already computed, just weight-and-average them." `metacont` = "I have the raw means, compute the effect *then* pool." Everything downstream — $\tau^2$, Knapp–Hartung, the output table — is identical. Choosing the wrong one isn't possible if you match the function to the columns you actually have.

!!! tip "▶ Verifying a meta-analysis"
    - **Right function for the data?** If a review had raw means/SDs but ran `metagen` on hand-computed effects, ask why — raw-data `metacont` is more transparent and reproducible. If it only had pre-calculated effects, `metagen` is correct.
    - **SMD vs MD — is standardization justified?** `sm = "MD"` is only valid when every study used the *same* measurement scale. Pooling mixed scales as a raw MD is a hard error; it must be SMD. Conversely, an SMD across studies that all used one scale throws away interpretability.
    - **Small-sample correction on?** For SMDs, expect `method.smd = "Hedges"` (i.e. Hedges' $g$). Plain Cohen's $d$ over small trials inflates the effect — flag it.
    - **Does the fixed/random gap get acknowledged?** Compare `$TE.random` with `$TE.fixed`. A large gap with a non-zero $\tau^2$ CI means the fixed number is misleading; the report should lead with random-effects.
    - **Was an estimator sensitivity check done?** A single `update(..., method.tau = ...)` re-run showing the conclusion holds is cheap; its absence for a borderline-significant result is a gap worth raising.

Next: what changes when the outcome is **binary** — risk ratios, odds ratios, and the Mantel–Haenszel weighting that inverse-variance can't safely do on sparse counts.


<div class="ep-nav" markdown>

[← The Random-Effects Model](../chapter-4/random-effects-model.md){ .md-button }

[Pooling Binary Outcomes (RR, OR, IRR) →](../chapter-4/pooling-binary-outcomes.md){ .md-button }

</div>
