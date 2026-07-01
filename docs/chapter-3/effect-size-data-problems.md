---
summary: '<p>The formulas in this chapter assume every study hands you exactly the inputs a metric needs — two means and two SDs for an SMD, a clean 2times2 for a risk ratio.</p><span class="toc-summary__sub">Key ideas</span><p class="toc-summary__chips">incompatible formats · more than one effect size · effect size and its standard error · pre-calculated · exclude · independent</p>'
---
# Common Problems: Data Formats & the Unit-of-Analysis Problem

> **Chapter 3 · Effect Sizes** · _AI-generated study companion to Harrer, Cuijpers, Furukawa & Ebert's *Doing Meta-Analysis with R* — not authoritative; trust the book._

<div class="ep-nav" markdown>

[← Effect Size Correction: Bias, Unreliability, Range Restriction](../chapter-3/effect-size-correction.md){ .md-button }

[The Fixed-Effect (Common-Effect) Model →](../chapter-4/fixed-effect-model.md){ .md-button }

</div>

The formulas in this chapter assume every study hands you exactly the inputs a metric needs — two means and two SDs for an SMD, a clean $2\times2$ for a risk ratio. Real papers don't cooperate. Two practical problems dominate the data-preparation stage, and both are places where a meta-analysis can be quietly wrong long before any pooling happens: studies report effects in **incompatible formats**, and a single study sometimes contributes **more than one effect size**, breaking the independence assumption. This is exactly the messy layer an automated pipeline is most likely to fumble, so it's high-value to audit.

## Different effect-size data formats

You want, say, `mean.e / sd.e / n.e / mean.c / sd.c / n.c` for an SMD. But one study reports only a pre-computed SMD with a confidence interval; another reports just the result of a $t$-test or ANOVA. You can't feed those into `metacont`. The escape hatch: recall from the first lesson that the *minimum* a study must yield is an **effect size and its standard error**. As long as you can back out those two numbers — Chapter 17's converters turn $t$-values, $F$-values, $p$-values, CIs, etc. into an effect + $SE$ — the study can be included via **pre-calculated** effect sizes.

For pre-calculated data the analysis function is `metagen`, and the data set needs only two columns:

- **`TE`** — the calculated effect size of each study.
- **`seTE`** — its standard error.

If even the converters can't rescue a study, the remaining options are to contact the authors for the raw numbers, and failing that, to **exclude** it.

!!! note "Simplify"
    Two roads into a meta-analysis: **raw** (hand `metacont`/`metabin` the summary stats and let it compute effects) or **pre-calculated** (do the conversion yourself, then hand `metagen` a `TE` and a `seTE`). Mixed-format corpora are normal — the job is to get *every* study onto one common effect-size scale with a valid $SE$, converting the awkward ones first. Where the conversion happens is Chapter 17's territory; the failure mode to watch is a conversion that's silently wrong.

## The unit-of-analysis problem

Meta-analysis assumes each effect size is **independent**. A study breaks that when it contributes two or more correlated effects — the **unit-of-analysis problem**. It arises two ways.

**(1) More than two groups.** A trial with treatment A, treatment B, and a shared control C yields two effects, $\hat\theta_{\text{A-C}}$ and $\hat\theta_{\text{B-C}}$. Both reuse control group C — **double-counting** — so they're correlated (with equal group sizes, $r = 0.5$). Double-counting makes the effects look *more precise* than they are, which **inflates their weight** and distorts the pooled result. Three fixes:

1. **Split the shared group.** Divide C's sample (and its events, if binary) evenly across the two comparisons — e.g. treat $n=200$ as $n=100$ in each. This removes the fake precision, though the effects stay correlated.
2. **Remove a group.** Drop one comparison entirely. Clean, but throws away information.
3. **Combine groups.** Merge A and B into one arm, then compare to C — one comparison, no double-counting, no correlation. **Cochrane's recommended** default. The risk: if A and B are genuinely different treatments, lumping them can hide which one worked.

**(2) Multiple instruments.** A study measures the outcome with two scales (no gold standard) and reports an effect for each. Same sample → correlated effects → double-counting again. Three approaches:

- **Select one**, using a *pre-specified* instrument hierarchy (decided in the analysis plan, not after seeing results).
- **Aggregate** the study's effects into one — but this needs the within-study correlation, which is usually unknown.
- **Model it** with a **three-level meta-analysis** (Chapter 10) that lets a study contribute multiple dependent effects properly.

!!! example "Why double-counting inflates weight"
    Control arm C ($n=200$) is compared once to A and once to B, and *both* comparisons enter the pool. C's 200 people effectively vote twice, so each effect's $SE$ looks smaller than it should — and since weight $\propto 1/SE^2$, the study grabs more than its fair share of the pooled estimate. Splitting C into $100 + 100$, or combining A and B, restores an honest weight.

## In R

There's little to run here — this is a data-shaping stage, not a computation. The one function to know is `metagen`, the entry point for pre-calculated effects:

```r
# For studies you had to convert to an effect + SE yourself:
# supply just TE (effect size) and seTE (its standard error).
metagen(TE = TE, seTE = seTE, studlab = Author, data = your_data)
```

The multi-arm remedies (splitting or combining groups) and effect aggregation are handled by helper functions in Chapter 17 before the data ever reaches `metagen`; the three-level model is a different fitting call covered in Chapter 10.

!!! tip "▶ Verifying a meta-analysis"
    - **Multi-arm trial entered twice.** If a study with a shared control contributes two rows to the forest plot as if independent, the control is double-counted and its weight is inflated. Ask which handling was used — split, remove, or combine — and confirm *something* was.
    - **Multiple outcomes from one study, pooled as independent.** Two scales (or two timepoints) from the same sample entered as separate effects violate independence. Expect a pre-specified instrument hierarchy, aggregation, or a three-level model — not naive inclusion.
    - **Converted effects.** Effects reverse-engineered from $t$/$F$/$p$/CIs are more error-prone than raw ones. Spot-check a couple of conversions against the source paper — a mis-read $t$ or a lost sign silently corrupts the pool.
    - **Systematic exclusions.** If studies were dropped for "unusable format", ask whether the drops are random. If null or poorly-reported trials are disproportionately excluded, the corpus itself is now biased before pooling begins.

Next chapter: with clean, independent effect sizes and their standard errors in hand, we finally **pool** them — starting with the fixed-effect and random-effects models.


<div class="ep-nav" markdown>

[← Effect Size Correction: Bias, Unreliability, Range Restriction](../chapter-3/effect-size-correction.md){ .md-button }

[The Fixed-Effect (Common-Effect) Model →](../chapter-4/fixed-effect-model.md){ .md-button }

</div>
