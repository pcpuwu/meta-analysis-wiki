---
summary: '<p>&quot;Multilevel meta-analysis&quot; sounds like an exotic technique. It is not. Every meta-analysis you have ever read is already a multilevel model — you just were not told.</p><span class="toc-summary__sub">Key ideas</span><p class="toc-summary__chips">Every · you observe · sampling error · between-study heterogeneity · two levels · nested</p><span class="toc-summary__sub">Key formulas</span><div class="toc-summary__math"><span class="arithmatex">\(\text{Level 1 (participants):}\quad \hat\theta_k = \theta_k + \epsilon_k\)</span><span class="arithmatex">\(\hat\theta_{ij} = \mu + \zeta_{(2)ij} + \zeta_{(3)j} + \epsilon_{ij}\)</span></div>'
---
# The Multilevel Nature of Meta-Analysis

> **Chapter 10 · "Multilevel" Meta-Analysis** · _AI-generated study companion to Harrer, Cuijpers, Furukawa & Ebert's *Doing Meta-Analysis with R* — not authoritative; trust the book._

<div class="ep-nav" markdown>

[← Which Method Should I Use?](../chapter-9/which-pub-bias-method.md){ .md-button }

[Fitting Three-Level Models in R →](../chapter-10/three-level-models-in-r.md){ .md-button }

</div>

"Multilevel meta-analysis" sounds like an exotic technique. It is not. **Every** meta-analysis you have ever read is already a multilevel model — you just were not told. The random-effects model from Chapter 4 quietly assumes a two-level structure, and understanding that is the key to spotting when you need a *third* level. This matters directly for supplement trials: a single study often reports several effect sizes (multiple outcomes, timepoints, or measurement instruments on the same participants). Pooling those as if they were separate independent studies is a classic, silent error — and the three-level model is the fix.

## Why a meta-analysis is already two levels

Go back to the random-effects model. An observed effect in study $k$ misses the overall mean for two reasons — chance, and real between-study differences:

$$\hat\theta_k = \mu + \zeta_k + \epsilon_k$$

- $\hat\theta_k$ — the effect size **you observe** in study $k$.
- $\mu$ — the **mean of the distribution of true effects** (what the meta-analysis estimates).
- $\epsilon_k$ — **sampling error**: study $k$ drew a finite sample, so its estimate lands off its own true effect $\theta_k$ by chance.
- $\zeta_k$ — **between-study heterogeneity**: study $k$'s *own* true effect $\theta_k$ is itself a draw from the distribution of true effects, sitting a distance $\zeta_k$ from $\mu$.

Those two error terms are not decoration — they are **two levels**. Split the one-line model back into the two equations it was built from:

$$\text{Level 1 (participants):}\quad \hat\theta_k = \theta_k + \epsilon_k$$

$$\text{Level 2 (studies):}\quad \theta_k = \mu + \zeta_k$$

Substitute the second into the first and you recover the random-effects model exactly. (Set $\zeta_k = 0$ and you get the fixed-effect model — one level.) So the structure was always there: **participants (level 1) are nested within studies (level 2).**

![The two-level structure of the conventional random-effects model: participants nested within studies.](multilevel-model_col_sep.png){ .slide }
_Multilevel structure of the conventional random-effects model — Fig. 10.1, *Doing Meta-Analysis with R* (Harrer et al.)._
{ .slide-cap }

At level 1 sit the participants (patients, specimens). At level 2 sit the studies they belong to. When you run a meta-analysis, level-1 data usually arrives already pooled — the paper hands you a mean and SD, not raw participant rows — and your job is to pool at level 2. This nesting of participants within studies is what statisticians call **nested** data.

## When you need a third level

Now the problem this chapter exists to solve. A core assumption of pooling is **statistical independence** of the effect sizes. If effects are actually **dependent** (correlated), that dependence *artificially reduces heterogeneity* and inflates false positives — the **unit-of-analysis error**. Dependence has two common sources (Cheung 2014):

- **Introduced by the original authors.** One study collects data at multiple sites, compares several interventions to one shared control group, or measures the same outcome with several questionnaires. Each produces multiple effect sizes from overlapping participants — they cannot be independent.
- **Introduced by you, the meta-analyst.** For example, studies from the same cultural region, or the same research group, may resemble each other more than studies drawn at random. You have grouped them, and the grouping induces correlation.

You handle this by adding a **third level**. The idea: individual effect sizes (level 2) are **nested within clusters** (level 3), where a cluster $\kappa$ is a study (many effects per study) or a subgroup of studies (many studies per subgroup). This gives a **three-level model**, written as three stacked equations:

$$\text{Level 1:}\quad \hat\theta_{ij} = \theta_{ij} + \epsilon_{ij}$$

$$\text{Level 2:}\quad \theta_{ij} = \kappa_{j} + \zeta_{(2)ij}$$

$$\text{Level 3:}\quad \kappa_{j} = \mu + \zeta_{(3)j}$$

Read $ij$ as "effect size $i$ nested in cluster $j$"; $\kappa_j$ is the average effect in cluster $j$; $\mu$ is the overall average. Collapse them into one line:

$$\hat\theta_{ij} = \mu + \zeta_{(2)ij} + \zeta_{(3)j} + \epsilon_{ij}$$

The payoff is the two heterogeneity terms — where the random-effects model had one, this has two:

- $\epsilon_{ij}$ — **sampling error** (level 1), as always.
- $\zeta_{(2)ij}$ — **within-cluster** heterogeneity (level 2): the true effects inside cluster $j$ scatter around that cluster's mean $\kappa_j$. Its variance is $\tau^2_{\text{Level 2}}$.
- $\zeta_{(3)j}$ — **between-cluster** heterogeneity (level 3): cluster means scatter around $\mu$. Its variance is $\tau^2_{\text{Level 3}}$.

![A three-level model adds a cluster layer: effect sizes nested within clusters (e.g. studies), clusters pooled to the overall effect.](multilevel-model2_col_sep.png){ .slide }
_Structure of the three-level meta-analysis model — Fig. from §10.1, *Doing Meta-Analysis with R* (Harrer et al.)._
{ .slide-cap }

!!! note "Simplify"
    A conventional random-effects meta-analysis splits total variation into **two** buckets: chance (sampling error) and real between-study differences ($\tau^2$). A three-level model splits that second bucket **in two**: differences *within* a cluster ($\tau^2_{\text{Level 2}}$) and differences *between* clusters ($\tau^2_{\text{Level 3}}$). So instead of one heterogeneity variance you now estimate two, and you can ask "how much of the spread lives inside studies vs between studies?" — a question the two-level model literally cannot pose. `{metafor}` fits these by (restricted) maximum likelihood.

Why does ignoring this hurt? Treating five correlated effects from one trial as five independent studies fakes precision you do not have. The pooled standard error comes out too small, the confidence interval too narrow, and a null result can masquerade as significant. That is the unit-of-analysis error in one sentence.

!!! tip "▶ Verifying a meta-analysis"
    - **Does any study contribute more than one effect size?** Scan for repeated study/author labels in the data. If one trial reports several outcomes, timepoints, arms-vs-one-control, or instruments and they were all thrown into a flat two-level pool as independent — challenge it. The CI is falsely narrow and heterogeneity is understated.
    - **Was independence assumed by default?** A supplement meta-analysis that never mentions dependence, clustering, or a three-level model, yet clearly has multi-outcome trials, has probably committed the **unit-of-analysis error**. Ask whether effects were clustered by study.
    - **Is there a grouping you introduced?** If studies cluster naturally (same research group, same lab, same cultural region), that is a candidate third level. Un-modeled clustering by research group can smuggle correlated results in as if independent.
    - **Watch the direction of the bias:** dependence *shrinks* apparent heterogeneity and *inflates* false positives. A suspiciously tight CI on a multi-outcome-per-trial pool is the tell.

Next: how to actually fit this in R with `metafor::rma.mv`, and how to read the two $\tau^2$ estimates it hands back.


<div class="ep-nav" markdown>

[← Which Method Should I Use?](../chapter-9/which-pub-bias-method.md){ .md-button }

[Fitting Three-Level Models in R →](../chapter-10/three-level-models-in-r.md){ .md-button }

</div>
