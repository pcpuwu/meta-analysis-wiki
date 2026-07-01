---
summary: '<p>Every method in the previous chapters — pooling, heterogeneity, meta-regression — silently assumes one thing: that the studies you collected are a comprehensive or at…</p><span class="toc-summary__sub">Key ideas</span><p class="toc-summary__chips">Publication bias · unfavourable or null results · file-drawer problem · unpublished · reproduce the selection filter · the pooled effect is biased upward</p>'
---
# What Is Publication Bias?

> **Chapter 9 · Publication Bias** · _AI-generated study companion to Harrer, Cuijpers, Furukawa & Ebert's *Doing Meta-Analysis with R* — not authoritative; trust the book._

<div class="ep-nav" markdown>

[← Multiple Meta-Regression, Interactions & Pitfalls](../chapter-8/multiple-meta-regression.md){ .md-button }

[Funnel Plots & Small-Study Effects →](../chapter-9/funnel-plots.md){ .md-button }

</div>

Every method in the previous chapters — pooling, heterogeneity, meta-regression — silently assumes one thing: that the studies you collected are a **comprehensive or at least representative** sample of all the evidence that exists. **Publication bias** is what happens when that assumption fails in a *systematic* way. Formally, publication bias exists when **the probability that a study gets published depends on its results** (Rothstein, Sutton & Borenstein 2005) — and there is broad evidence that a study is more likely to reach the public when its findings are statistically significant or confirm the original hypothesis. The studies that go missing are not missing at random; they are disproportionately the ones with **unfavourable or null results**. This is also called the **file-drawer problem**: the disappointing trials sit in a drawer, never written up.

The book's motivating story is antidepressants. Through the 1990s, meta-analyses of *published* SSRI trials made the drugs look clearly effective. Irving Kirsch and colleagues (2002, *The Emperor's New Drugs*) used a Freedom-of-Information request to pull the **unpublished** trials that companies had filed with the FDA — and once those were added, the benefit over placebo shrank to something clinically negligible. Whether or not you accept Kirsch's conclusion, the mechanism is the one you must worry about as an auditor: pool only what got published, and you don't estimate the true effect, you **reproduce the selection filter**. The book's image is measuring an iceberg by its tip — you can measure the visible part perfectly and still be badly wrong about the whole.

## Why it inflates the pooled effect

The damage is directional, not just noisy. If null and negative results are the ones preferentially withheld, the surviving effects skew high, so **the pooled effect is biased upward** — you overestimate benefit, and you may also overlook harms. No statistical model fixes this on its own: a pooling model is only as good as the data fed to it, and "even the best statistical model will only reproduce inherent biases." For a supplement→outcome pipeline this is the single most consequential threat, because supplement literatures are exactly where small, industry-adjacent, positive trials proliferate and null replications quietly vanish.

## It is one of a family of reporting biases

Publication bias (whole studies missing) is the headline case, but the book lists several **other non-reporting biases** (Page et al. 2020) that also thin the evidence you can find:

- **Citation bias** — null/inconclusive studies get cited less, so reference-chasing searches miss them.
- **Time-lag bias** — positive results are published *sooner*; the null counterparts are still in the pipeline when you search, so a recent literature looks rosier than it is.
- **Multiple (duplicate) publication bias** — "successful" studies get sliced across several papers ("salami slicing"), so you are more likely to stumble on at least one copy, over-weighting them.
- **Language bias** — non-English results are harder to find; if they differ systematically from the English ones, that skews the pool.
- **Outcome reporting bias** — the study *is* published, but only the outcomes that "worked" are reported; the disappointing pre-specified outcome is simply dropped, so its result is still missing from your meta-analysis.

## And the published record can itself be bent

Even with a perfect search, results can be distorted by **questionable research practices (QRPs)** — abuses of "researcher degrees of freedom." The two the book names:

- **p-hacking** — tweaking outlier rules, subgroups, or missing-data handling until $p < 0.05$ is reached.
- **HARKing** ("hypothesizing after the results are known") — inventing an a-priori hypothesis around whatever came out significant, or dropping the hypotheses that failed (which feeds outcome reporting bias).

These matter because the statistical methods in the rest of this chapter cannot see whole studies that never existed on paper — they can only inspect **properties of the data you did collect** that *may* be indicative of bias. None of them detects publication bias directly. The best defence is upstream: search **grey literature** (dissertations, preprints, government reports, conference proceedings) and trial registries (ICTRP, OSF Registries), and ask authors for unpublished data. One large study (McAuley et al. 2000) found that including grey/unpublished literature helps avoid over-estimating the true effect.

!!! tip "▶ Verifying a meta-analysis"
    - **No publication-bias section at all?** For a supplement→health-outcome review this is a hard red flag. Ask where the funnel plot, Egger's test, or selection-model sensitivity analysis is.
    - **Published-only search.** If the search string hit journals and PubMed but *no* registries, preprint servers, or grey literature, treat the pooled effect as an **upper bound** — the missing trials are the null ones.
    - **Outcome-reporting smell.** If the trials measured many outcomes but the meta-analysis reports only the one that pooled significant, ask for the registered/pre-specified outcome list. A dropped primary outcome is invisible bias.
    - **Industry + small + all-positive.** A pile of small manufacturer-adjacent trials that *all* clear $p<0.05$ is the classic file-drawer signature — flag it before you even open the funnel plot.
    - **Remember the ceiling.** Every statistical test in this chapter can only *hint* at bias from the surviving data; none proves it and none recovers the missing studies. Don't let a "passed Egger's test" be sold as "no publication bias."

Next: **funnel plots** — the visual workhorse for spotting the small-study asymmetry that publication bias tends to leave behind.


<div class="ep-nav" markdown>

[← Multiple Meta-Regression, Interactions & Pitfalls](../chapter-8/multiple-meta-regression.md){ .md-button }

[Funnel Plots & Small-Study Effects →](../chapter-9/funnel-plots.md){ .md-button }

</div>
