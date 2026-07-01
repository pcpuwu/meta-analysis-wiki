---
summary: '<p>A pooled effect is only as trustworthy as the studies feeding it. Chapters 4–9 taught you to combine effects and probe heterogeneity and publication bias; this chapter…</p><span class="toc-summary__sub">Key ideas</span><p class="toc-summary__chips">internal validity · risk-of-bias · robvis · summary bar plot · second-to-last · RoB-2</p>'
---
# Risk-of-Bias Data & Summary Plots

> **Chapter 15 · Risk of Bias Plots** · _AI-generated study companion to Harrer, Cuijpers, Furukawa & Ebert's *Doing Meta-Analysis with R* — not authoritative; trust the book._

<div class="ep-nav" markdown>

[← Power for Subgroup Analyses](../chapter-14/power-for-subgroups.md){ .md-button }

[Traffic-Light Plots →](../chapter-15/traffic-light-plots.md){ .md-button }

</div>

A pooled effect is only as trustworthy as the studies feeding it. Chapters 4–9 taught you to combine effects and probe heterogeneity and publication bias; this chapter is about the other half of credibility — the **internal validity** of each included trial, judged with a domain-based **risk-of-bias** tool and then *shown*, not just tabulated. The book (this chapter is by Luke McGuinness, the author of the package) uses the **{robvis}** package to turn a risk-of-bias assessment table into the two figures the Cochrane Handbook asks for: a **summary bar plot** (this lesson) and a traffic-light plot (next lesson). For an engineer auditing an LLM pipeline that already runs RoB-2, these plots are exactly how the pipeline's per-study judgments should surface to a human reviewer.

## The data format {robvis} expects

Everything starts from one tidy table — one row per study, one column per bias domain — and `{robvis}` is strict about its shape. Set it up in a spreadsheet, export to CSV, and read it in:

```r
library(robvis)
my_rob_data <- read.csv("robdata.csv", header = TRUE)   # one row per study
```

The column contract:

- **Column 1** is named `Study` and holds the study identifier (e.g. *Anthony et al, 2019*).
- **Middle columns** are the per-domain judgments — one column per domain.
- The **second-to-last** column is named `Overall` (the study-level judgment).
- The **last** column is named `Weight` — a measure of each study's precision (its meta-analysis weight, or the sample size if no pool was run).

For **RoB-2**, which has 5 domains, that is 8 columns in all: `Study`, `D1`–`D5`, `Overall`, `Weight`. A crucial convenience: for the RoB2, ROBINS-I and QUADAS-2 templates the **domain column names don't matter** — `{robvis}` overwrites them with the correct tool-specific domain titles, which is why the example data ships them as bare `D1`, `D2`, … The package bundles a ready example set per tool: `data_rob2`, `data_robins`, `data_quadas`, `data_rob1`. Inspect one with `glimpse(data_robins)` and you'll see each domain stored as a factor of judgments like `Low`, `Moderate`, `Serious`, `Critical`, plus a numeric `Weight`.

## Templates — which tool you assessed with

`{robvis}` renders your data into a **template** matched to the assessment tool. It ships three primary ones plus a generic:

- **ROB2** — the current Cochrane tool for **randomised trials** (5 domains; judgments *Low / Some concerns / High*). This is what a supplement-RCT pipeline should be on.
- **ROBINS-I** — for **non-randomised** studies of interventions (7 domains; judgments *Low / Moderate / Serious / Critical*).
- **QUADAS-2** — for diagnostic-accuracy studies.
- **ROB1** — a generic template (Chapter 15.4) that accepts any number of user-named domains; the book explicitly discourages bending it to stand in for the stricter tools.

The template matters because it fixes both the domain labels and the *judgment vocabulary* — RoB-2 has three levels, ROBINS-I has four. Mixing them up is a giveaway that the tool was mislabelled.

## The summary bar plot

`rob_summary` draws, for each domain, a horizontal bar split into the proportion of studies at each judgment level:

```r
rob_summary(data = data_rob2, tool = "ROB2")   # weighted bars, RoB-2 template
```

![RoB-2 weighted summary bar plot: one horizontal bar per domain, split green (Low) / yellow (Some concerns) / red (High).](unnamed-chunk-474-1.png){ .slide }
_Weighted RoB-2 summary plot (`data_rob2`) — Ch. 15, *Doing Meta-Analysis with R* (Harrer et al.)._
{ .slide-cap }

Read it domain by domain (rows), colour by colour: green = *Low*, yellow = *Some concerns*, red = *High*. Here the randomisation and selective-reporting domains are almost all green, but **"Bias in measurement of the outcome"** is over half red — a systematic weakness across the evidence base, the kind of pattern a single overall grade would hide. The ROBINS-I template renders the same idea with its four-level red-scale (`Low / Moderate / Serious / Critical`):

![ROBINS-I summary plot: 7 domains, four-level colour scale from green Low to dark-red Critical.](unnamed-chunk-475-1.png){ .slide }
_ROBINS-I summary plot (`data_robins`) — note the four judgment levels vs RoB-2's three._
{ .slide-cap }

### Overall bar, and weighted vs unweighted

Two arguments carry the interpretive weight. `overall = TRUE` appends a bottom bar summarising the study-level `Overall` judgments — the single-glance "how good is this evidence overall":

```r
rob_summary(data = data_rob2, tool = "ROB2", overall = TRUE)
```

The more important one is `weighted`. **By default the bars are weighted by study precision** (`weighted = TRUE`), so a bar shows the proportion of *information* — not the proportion of *studies* — at each risk level, matching Cochrane guidance. Turn it off to weight every study equally:

```r
rob_summary(data = data_rob2, tool = "ROB2", weighted = FALSE)   # each study counts once
```

![Unweighted RoB-2 summary: same domains, bars now count studies equally rather than by precision.](unnamed-chunk-479-1.png){ .slide }
_Unweighted (`weighted = FALSE`) RoB-2 summary — compare the green fractions against the weighted plot above._
{ .slide-cap }

The gap between the two is diagnostic. If the **weighted** plot looks much greener than the **unweighted** one, your low-risk studies are the large, high-weight ones and the high-risk studies are small — reassuring. If it looks much *redder* when weighted, the opposite is true: the big, influential studies are the biased ones, and they are steering the pooled effect. Always ask which version you're being shown. (`colour = "colourblind"` swaps in a colour-blind-safe palette; you can also pass your own hex vector, ordered low→high risk.)

!!! tip "▶ Verifying a meta-analysis"
    - **RoB assessed but never plotted, or plotted but never used.** A summary plot that's all-green is meaningless if you can't reproduce it; a plot showing a mostly-red domain that never reappears in a sensitivity or subgroup analysis means the bias was measured and then ignored. Ask for the leave-out result.
    - **Wrong template for the design.** RoB-2 (3 levels) is for RCTs; ROBINS-I (4 levels) is for non-randomised studies. Supplement evidence pooling observational cohorts under a *RoB-2* plot is a category error — challenge it.
    - **Weighted plot hiding the problem.** A tidy green weighted bar plus a red unweighted one means the high-risk studies are the small ones — fine. The reverse means big biased studies dominate; demand the unweighted plot before trusting the pool.
    - **A mostly-red domain across studies** (e.g. outcome measurement in unblinded supplement trials with subjective endpoints) caps the credibility of the whole synthesis, however tight the confidence interval looks — this is the input GRADE downgrades on.
    - **Tool and version unstated.** "Risk of bias was low" with no named tool (RoB-2? ROBINS-I? an ad-hoc scale?) is unauditable — insist the tool and template be named.

Next: the **traffic-light plot** — the same judgments resolved down to the individual study × domain, so you can point at *which* study fails *which* domain.


<div class="ep-nav" markdown>

[← Power for Subgroup Analyses](../chapter-14/power-for-subgroups.md){ .md-button }

[Traffic-Light Plots →](../chapter-15/traffic-light-plots.md){ .md-button }

</div>
