---
summary: '<p>A conventional meta-analysis answers does this one treatment beat its control? But in a mature field there is rarely one treatment — migraine has many drugs and severa…</p><span class="toc-summary__sub">Key ideas</span><p class="toc-summary__chips">network meta-analysis · simultaneously · graph · indirectly · bridge · Direct evidence</p><span class="toc-summary__sub">Key formulas</span><div class="toc-summary__math"><span class="arithmatex">\(\hat\theta_{\text{A,C}}^{\text{indirect}} = \hat\theta_{\text{B,A}}^{\text{direct}} - \hat\theta_{\text{B,C}}^{\text{direct}}\)</span><span class="arithmatex">\(\text{Var}\!\left(\hat\theta_{\text{A,C}}^{\text{indirect}}\right) = \text{Var}\!\left(\hat\theta_{\text{B,A}}^{\text{direct}}\right) + \text{Var}\!\left(\hat\theta_{\text{B,C}}^{\text{direct}}\right)\)</span></div>'
---
# What Are Network Meta-Analyses? Direct & Indirect Evidence

> **Chapter 12 · Network Meta-Analysis** · _AI-generated study companion to Harrer, Cuijpers, Furukawa & Ebert's *Doing Meta-Analysis with R* — not authoritative; trust the book._

<div class="ep-nav" markdown>

[← Number Needed to Treat & Multi-Arm Studies](../chapter-17/nnt-and-multi-arm.md){ .md-button }

[Frequentist Network Meta-Analysis (netmeta) →](../chapter-12/frequentist-network-meta-analysis.md){ .md-button }

</div>

A conventional meta-analysis answers *does this one treatment beat its control?* But in a mature field there is rarely one treatment — migraine has many drugs and several non-drug options — and the question you actually care about is *which* one is best. That comparative question is what **network meta-analysis** (NMA, also called *mixed-treatment comparison* meta-analysis) exists to answer. It estimates the relative effect of several interventions **simultaneously** by weaving together every trial that touches any of them, even trials that never compared the two treatments you want to rank against each other.

The obstacle is that head-to-head trials are scarce. Two migraine drugs may never have been tested against each other, yet both may have been tested against placebo many times. NMA's core move is to *borrow* that shared comparator.

## The graph, and how indirect evidence is built

NMA is built on a **graph** — the mathematical object, not a chart. Each treatment is a **node** (a circle); each observed comparison is an **edge** (a line) between two nodes, labelled with the effect size $\hat\theta$ that trial measured. A trial comparing A to a wait-list B gives one edge, $\hat\theta^{\text{direct}}_{\text{B,A}}$. A second trial comparing C to the *same* B adds a second edge, $\hat\theta^{\text{direct}}_{\text{B,C}}$. Now A and C are not directly connected, but they are **indirectly** connected — B is the **bridge** on the path A → B → C.

![Three small networks: a single A–B edge, then a second C–B edge added, then the indirect A–C link routed through the shared comparator B.](graph3_col_sep.png){ .slide }
_Building indirect evidence: two direct edges sharing comparator B imply an A–C comparison — Fig. 12.x, *Doing Meta-Analysis with R* (Harrer et al.)._
{ .slide-cap }

**Direct evidence** is what a trial actually measured. **Indirect evidence** is the A–C effect *inferred* from the two direct edges. The inference is one subtraction (Dias et al. 2018):

$$\hat\theta_{\text{A,C}}^{\text{indirect}} = \hat\theta_{\text{B,A}}^{\text{direct}} - \hat\theta_{\text{B,C}}^{\text{direct}}$$

- $\hat\theta_{\text{A,C}}^{\text{indirect}}$ — the A-vs-C effect **no trial observed**, reconstructed from the network.
- $\hat\theta_{\text{B,A}}^{\text{direct}}$, $\hat\theta_{\text{B,C}}^{\text{direct}}$ — the two directly observed edges through the common comparator B.

The catch is precision. The variance of that indirect estimate is the **sum** of the two direct variances:

$$\text{Var}\!\left(\hat\theta_{\text{A,C}}^{\text{indirect}}\right) = \text{Var}\!\left(\hat\theta_{\text{B,A}}^{\text{direct}}\right) + \text{Var}\!\left(\hat\theta_{\text{B,C}}^{\text{direct}}\right)$$

Adding variances means indirect evidence is **always less precise** than direct evidence — which is only logical: a number you inferred deserves less confidence than one you observed. NMA's payoff is that it pools *all* of this — direct edges, indirect paths, and where both exist it combines them, tightening the estimate beyond what direct evidence alone would give.

## Transitivity and consistency — the load-bearing assumption

The subtraction above only holds under **transitivity**. Its plain meaning: the shared comparator B must behave *the same way* across the A-vs-B trials and the C-vs-B trials, so that "removing B" is legitimate. Formally, transitivity rests on **exchangeability** (Chapter 4's random-effects idea) — each comparison's true effect is a random, independent draw from one overarching distribution, whether that comparison was observed directly or filled in indirectly.

!!! note "Simplify"
    Transitivity breaks when **effect-modifiers are distributed unevenly across the edges**. If the A-vs-placebo trials enrolled young, mild cases and the C-vs-placebo trials enrolled old, severe cases, then "placebo" is not really the same anchor in both, and subtracting one from the other mixes populations rather than isolating A vs C. Transitivity **cannot be tested statistically** — you defend it by *design*, including only studies whose populations, methods and target condition are as similar as possible.

Its statistical shadow *can* be checked. **Consistency** means the direct and indirect estimates of the same comparison agree:

$$\theta_{\text{A,B}}^{\text{indirect}} = \theta_{\text{A,B}}^{\text{direct}}$$

When they disagree, you have **inconsistency** — a red flag that transitivity was violated somewhere. Two diagnostics (both covered in the next lessons) look for it: **net heat plots** and **node splitting**.

## Why this matters for ranking supplements

This is exactly the machinery a supplement-ranking product needs. But note the shape of the evidence: almost every supplement trial is *supplement-vs-placebo* — head-to-head trials (magnesium vs melatonin for sleep, say) barely exist. So the achievable network is a **star**: every supplement is one edge out to the shared placebo hub, with no direct edges between supplements. That is *feasible* — the star is connected, so every supplement can be ranked against every other **through placebo**. But it leans entirely on indirect evidence, which is both less precise (the variance-sum above) and maximally exposed to the transitivity assumption. A star network gives you almost no consistency check (few closed loops to compare direct against indirect), so transitivity here must be **argued from the trials' populations and designs**, not assumed. Ranking supplements is a legitimate NMA problem — but it is the demanding end of one.

!!! tip "▶ Verifying a meta-analysis"
    - **Is the network even connected?** If a treatment sits in a disconnected component, it *cannot* be compared to the rest — no amount of modelling fixes it. Ask to see the network graph before any ranking.
    - **Was transitivity argued, or assumed?** A credible NMA has a paragraph justifying that effect-modifiers (age, severity, dose, outcome timing) are balanced across comparisons. Its *absence* is the single biggest tell of a weak NMA — challenge it.
    - **Is the conclusion resting on indirect evidence for a comparison that has direct trials?** If direct evidence exists, indirect-only reasoning there is a choice that needs defending (Edwards et al. 2009).
    - **Star network dressed up as a rich one?** If every edge routes through one comparator, precision and consistency claims are weaker than a densely-connected network implies. Read the graph's topology, not just the forest plot.

Next: the frequentist implementation — how `{netmeta}` turns this graph into estimates, a league table, a ranking, and inconsistency diagnostics.


<div class="ep-nav" markdown>

[← Number Needed to Treat & Multi-Arm Studies](../chapter-17/nnt-and-multi-arm.md){ .md-button }

[Frequentist Network Meta-Analysis (netmeta) →](../chapter-12/frequentist-network-meta-analysis.md){ .md-button }

</div>
