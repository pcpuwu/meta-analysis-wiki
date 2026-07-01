---
summary: '<p>After five methods, the natural question is: just pick the best one and move on? The book&#x27;s answer is a flat no — and this is the most important sentence in the chapte…</p><span class="toc-summary__sub">Key ideas</span><p class="toc-summary__chips">no effect · evidential value present · run several and read the range · robustness · genuinely uncertain · range of credible true effects</p>'
---
# Which Method Should I Use?

> **Chapter 9 · Publication Bias** · _AI-generated study companion to Harrer, Cuijpers, Furukawa & Ebert's *Doing Meta-Analysis with R* — not authoritative; trust the book._

<div class="ep-nav" markdown>

[← Selection Models](../chapter-9/selection-models.md){ .md-button }

[The Multilevel Nature of Meta-Analysis →](../chapter-10/the-multilevel-nature.md){ .md-button }

</div>

After five methods, the natural question is: just pick the best one and move on? The book's answer is a flat **no** — and this is the most important sentence in the chapter for an auditor. Publication-bias correction is an active research area, many head-to-head evaluations exist, and **no method consistently outperforms the others** (Carter et al. 2019). There is no "best" to pick.

The reason this matters is not academic. On the *single* ThirdWave data set used throughout this chapter, the corrected "true effect" ranged from **practically zero to $g = 0.59$** depending on method:

- **Funnel + Egger's test** — clear asymmetry, small-study effects present ($\hat\beta_0 = 4.11$, $p<0.001$).
- **Trim-and-fill** — $g = 0.58 \rightarrow 0.34$ (moderate downward correction).
- **PET-PEESE** — corrected effect *negative* and implausible → read as **no effect** (over-correction).
- **Limit meta-analysis** — adjusted effect $\approx 0$.
- **P-curve** — **evidential value present**; effect is real ($d = 0.389$).
- **Three-parameter selection model** — $g = 0.59$ (no bias) at cut-point 0.025, but $g = 0.37$ at cut-point 0.05.

Same studies, and the conclusion swings from "the effect evaporates" to "the effect is robust." That spread is not a failure of the analyst — it is the honest signal. **The choice of method can drive the conclusion**, so no single number can be trusted.

## The book's guidance: triangulate

Because you can never know which method suits your data or whether its result is trustworthy, the recommendation is to **run several and read the range**:

- If PET-PEESE, p-curve, *and* the selection model all land near the original pooled effect → confidence in **robustness**.
- If they scatter (as in ThirdWave) → the impact of bias is **genuinely uncertain**, and so is the pooled effect. Report that uncertainty rather than cherry-picking the reassuring method.

Think of the collection of corrected estimates as a **range of credible true effects**, not a set of competing point answers.

## Their comparative strengths and weaknesses

The book's Table 9.1 summarizes when each is (un)trustworthy:

| Method | Strength | Weakness |
|:--|:--|:--|
| **Trim-and-fill** | Very widely used; easy to interpret. | Often under-corrects (misses a truly-zero effect); unreliable under high heterogeneity; frequently beaten by others. |
| **PET-PEESE** | Simple, intuitive, easy to run. | Can massively over- or under-estimate; weak with few studies, small samples, high heterogeneity. |
| **Limit meta-analysis** | Like PET-PEESE but explicitly models $\tau^2$. | Less well studied; can fail at very low $K$ (<10) and high heterogeneity. |
| **P-curve** | Beats others (esp. trim-and-fill) when its assumptions hold; controls for p-hacking. | Assumes little/no heterogeneity; needs enough significant effects; harder to communicate. |
| **Selection models** | Can model *any* selection process; three-parameter model performs well. | Valid only if the assumed selection model is right; assume small-study effects aren't the cause; need background knowledge. |

## The honest bottom line

Two caveats close the chapter and should anchor your review:

1. **All of these are weak when heterogeneity is high.** No method gives acceptable results at $I^2 \approx 75\%$ (van Aert et al. 2016). When heterogeneity is that high, a publication-bias analysis is best **avoided altogether**; removing outliers or working in more homogeneous subgroups is a practical workaround but does not solve the underlying problem. Since supplement literatures are usually both small and heterogeneous, this caveat bites hard.
2. **Statistics are the weak defence.** Every statistical "proof" of publication bias is weak at best. The genuinely effective mitigations are **upstream**: a thorough search for unpublished/grey evidence and trial registries, and changing publication practices — not any post-hoc correction.

!!! tip "▶ Verifying a meta-analysis"
    - **Only one method reported.** A single publication-bias test (usually trim-and-fill) is insufficient — demand at least two or three across the families (asymmetry-based, p-curve, selection model) and check whether they *agree*.
    - **Cherry-picked method.** If a review ran several but headlines only the one that preserved the effect, that is the tell. Ask for *all* the corrected estimates and read the range.
    - **Bias analysis on high-$I^2$ data.** If $I^2 \approx 75\%$ and they still report a confident corrected effect, discount it — no method is reliable there. Ask whether subgroup/outlier-removed analyses were done, and note even those don't fully fix it.
    - **Statistical test used to *replace* a real search.** A passed Egger's test is not a substitute for searching registries and grey literature. If the search was published-only, the bias question is *unresolved* no matter how many tests were run.
    - **Convergence is the currency.** For a supplement→outcome claim, the strongest statement is "the corrected effect stays materially the same across trim-and-fill, PET-PEESE, and a selection model." Divergence means the effect size is not yet trustworthy — say so.

That closes the publication-bias toolkit: no single method suffices, all are weak with few or heterogeneous studies, and the honest deliverable is a *range* plus a judgement about how upstream search quality holds up.


<div class="ep-nav" markdown>

[← Selection Models](../chapter-9/selection-models.md){ .md-button }

[The Multilevel Nature of Meta-Analysis →](../chapter-10/the-multilevel-nature.md){ .md-button }

</div>
