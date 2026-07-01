---
summary: '<p>Subgroup analyses feel powerful. A meta-analysis pools tens of thousands of participants — orders of magnitude more than any single trial — so surely it can resolve &quot;d…</p><span class="toc-summary__sub">Key ideas</span><p class="toc-summary__chips">It usually cannot · overlap heavily · subgroup power analysis · correlation across studies · confounding · mean age</p>'
---
# Limitations & Pitfalls of Subgroup Analyses

> **Chapter 7 · Subgroup Analyses** · _AI-generated study companion to Harrer, Cuijpers, Furukawa & Ebert's *Doing Meta-Analysis with R* — not authoritative; trust the book._

<div class="ep-nav" markdown>

[← The Fixed-Effects (Plural) Model](../chapter-7/the-fixed-effects-plural-model.md){ .md-button }

[Subgroup Analysis in R →](../chapter-7/subgroup-analysis-in-r.md){ .md-button }

</div>

Subgroup analyses *feel* powerful. A meta-analysis pools tens of thousands of participants — orders of magnitude more than any single trial — so surely it can resolve "does it work better in older people / at higher doses / in deficient populations?" **It usually cannot.** More total participants does **not** buy more power to detect *subgroup differences*, and mistaking a null subgroup test for a proof of equivalence is the single most common way a subgroup claim goes wrong. This lesson is the reviewer's watch-list: the four failure modes the book names, and why each one bites hardest exactly where a supplement pipeline wants to make its most interesting claims.

## Why the power is low

Detecting a difference *between* subgroups is much harder than detecting a treatment effect *within* one, for two compounding reasons (Hedges & Pigott 2004):

- **Random-effects pooling widens each subgroup's CI.** Studies within a subgroup are pooled random-effects, so any within-subgroup heterogeneity inflates the standard error of $\hat\mu_g$. Wide subgroup CIs **overlap heavily**, and overlapping intervals make a significant between-group difference hard to reach — *even when a real difference exists*.
- **The effect you are chasing is smaller.** The gap between, say, self-report and expert-rated outcomes is typically far smaller than the gap between treatment and control. Small target effects need more power, and you have less of it.

The practical consequence is a rule of thumb worth memorising: subgroup analyses only make sense when the meta-analysis has **at least $K = 10$ studies** (Schwarzer, Carpenter & Rücker 2015). Below that, the between-groups test is mostly noise. You *can* run a **subgroup power analysis** beforehand (Chapter 14.3) to find the minimum detectable difference — but the book is emphatic that this is a *diagnostic*, never a licence to declare equivalence.

!!! warning "Absence of evidence is not evidence of absence"
    A non-significant $Q_{\text{between}}$ does **not** mean the subgroups are equivalent. It means you failed to detect a difference — which, given the low power above, is the *expected* outcome even when a difference is real. Declaring "the effect is the same across doses/ages/formulations" from a null subgroup test is a misinterpretation. This gets "particularly explosive" (the book's phrase) when a stakeholder — a supplement maker, say — has a vested interest in showing two products, or two dose levels, are *equally* good. Subgroup analysis cannot prove equivalence.

## Subgroup analyses are observational — even inside an all-RCT meta-analysis

This one surprises people. Each included trial may be a clean RCT, so the *treatment-vs-control* contrast within a study is causal. But the **assignment of studies to subgroups was not randomised.** Which trials happened to use treatment A versus B, high versus low dose, one population versus another — that was decided by the world, not by you. So a subgroup difference is a **correlation across studies**, wide open to **confounding**. The book's example: treatment A looks better than B, but the A-trials also used weaker (e.g. waitlist) control groups than the B-trials — so the "treatment-type" difference is confounded with control-group type, and the two treatments could be equally effective. A subgroup difference is a *hypothesis-generator*, not causal evidence, no matter how many RCTs feed it.

## Ecological (aggregation) bias — the aggregate-data trap

The subtlest pitfall, and the one most likely to fool an automated pipeline that reads study-level numbers. Suppose you split studies by **mean age**: "elderly" if reported mean age > 65, "adult" otherwise. You find higher effects in the "elderly" subgroup and conclude the supplement works better in older people. **This reasoning is broken.** A study with mean age 67 still contains many people under 65; a study with mean age 60 contains many over 65. The higher effect in the "elderly" bucket could be driven *entirely by the younger individuals inside those studies*. You can even get the paradox where, across studies, higher mean age tracks higher effect, while for an *individual person* the effect *falls* with age. Inferring individual (**micro**-level) relationships from study-average (**macro**-level) ones is **ecological bias** (Thompson & Higgins 2002; Piantadosi et al. 1988).

The book's rule is blunt: **never, ever use aggregate study information** to define subgroups or as a meta-regression predictor. The bias is *only* neutralised when a characteristic is **uniform within each study** — e.g. some trials enrolled *only* under-18s and others *only* adults. Then the subgroup label describes every participant, and ecological bias is largely gone (though ordinary confounding still remains). "Percent female," "mean baseline severity," "average dose" are all aggregate — treat any subgroup built on them as suspect.

## The dos & don'ts, distilled

!!! note "Simplify"
    The book's four-point summary, in one breath:

    1. **$K < 10$ studies → don't bother.** Too little power for a between-groups test to mean anything.
    2. **No difference found ≠ subgroups equivalent.** A null $Q_{\text{between}}$ proves nothing about sameness.
    3. **It's observational.** Subgroup differences can be confounded even when every study is an RCT — never causal.
    4. **No aggregate data.** Mean age, % female, average dose → ecological bias. Only use characteristics that hold for *every* participant in the study.

    A fifth, implicit throughout: **declare the subgroups a priori**, or you are just mining the data for a story.

!!! tip "▶ Verifying a meta-analysis"
    - **Count the studies.** Fewer than ~10 total (or a subgroup with only 2–3) → the between-groups test is underpowered; discount any "difference" or "no difference" read off it.
    - **Watch for equivalence claims from a null test.** "Works equally well across doses/ages" backed by a non-significant $Q_{\text{between}}$ is invalid — ask for an equivalence analysis or a power analysis, not a null $p$-value.
    - **Hunt the confounder.** For any subgroup difference, ask what else differs between those study sets (control type, era, region, sponsor). All-RCT does not make the *subgroup* contrast causal.
    - **Aggregate or individual-level split?** If subgroups are defined by a study *mean* or *proportion* (mean age, % female, average dose), suspect ecological bias — the individual-level story may be the opposite of the study-level one.
    - **Post-hoc split?** A subgroup that appears only in the results, not the protocol, is a red flag for multiplicity/fishing.

Next: running the analysis in R — reading the subgroup table, the between-groups test, and the common-vs-separate $\tau^2$ choice.


<div class="ep-nav" markdown>

[← The Fixed-Effects (Plural) Model](../chapter-7/the-fixed-effects-plural-model.md){ .md-button }

[Subgroup Analysis in R →](../chapter-7/subgroup-analysis-in-r.md){ .md-button }

</div>
