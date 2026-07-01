---
summary: '<p>Heterogeneity (Chapter 5) tells you that studies disagree; outlier and influence analyses tell you which studies misbehave. Neither tells you why.</p><span class="toc-summary__sub">Key ideas</span><p class="toc-summary__chips">subgroup analysis · moderator analysis · omnibus test · fixed levels of a characteristic · several · fixed</p><span class="toc-summary__sub">Key formulas</span><div class="toc-summary__math"><span class="arithmatex">\(Q = \sum_{k=1}^{K} w_k\left(\hat\theta_k - \hat\theta\right)^2\)</span><span class="arithmatex">\(Q_{\text{total}} = Q_{\text{within}} + Q_{\text{between}}, \qquad Q_{\text{between}} = \sum_{g=1}^{G} w_g\left(\hat\mu_g - \hat\theta\right)^2\)</span></div>'
---
# The Fixed-Effects (Plural) Model

> **Chapter 7 · Subgroup Analyses** · _AI-generated study companion to Harrer, Cuijpers, Furukawa & Ebert's *Doing Meta-Analysis with R* — not authoritative; trust the book._

<div class="ep-nav" markdown>

[← Drapery Plots](../chapter-6/drapery-plots.md){ .md-button }

[Limitations & Pitfalls of Subgroup Analyses →](../chapter-7/limitations-of-subgroup-analyses.md){ .md-button }

</div>

Heterogeneity (Chapter 5) tells you *that* studies disagree; outlier and influence analyses tell you *which* studies misbehave. Neither tells you **why**. A **subgroup analysis** (also called a **moderator analysis**) does: you split the studies by some pre-declared characteristic — treatment type, follow-up length, risk of bias, age band — and ask whether that characteristic explains the spread. In other words, you stop treating heterogeneity as pure nuisance and start treating it as *structured* variation that a scientific hypothesis might account for. For a supplement pipeline this is exactly the "does it work better in X than Y?" question — the place where a review turns a null overall result into an exciting "…but it works in the deficient/older/high-dose subset" claim. That claim is also where over-reach lives, so the model behind it is worth getting straight.

The book frames a subgroup analysis as two steps: **pool the effect within each subgroup**, then **statistically test whether the subgroup effects differ**.

## The model

Within each subgroup you run an ordinary meta-analysis. If you believe every study in a subgroup shares one true effect you could pool fixed-effect, but that is rarely realistic even after splitting — so in practice you run a **separate random-effects meta-analysis per subgroup**, yielding a pooled effect $\hat\mu_g$ for each subgroup $g$. Each subgroup then has its own between-study heterogeneity $\hat\tau^2_g$; because a subgroup can be small ($k_g \le 5$) and its $\hat\tau^2_g$ therefore wildly imprecise, the book notes these are **often replaced with a single $\tau^2$ pooled across subgroups** — a *common* estimate every subgroup shares.

To test whether the subgroups genuinely differ, the trick (Borenstein & Higgins 2013) is to **pretend each subgroup's pooled effect is the observed effect of one big study**. With $G=3$ subgroups you now have three "studies," and you ask the same question Cochran's $Q$ asked in Chapter 5: is the scatter among them bigger than sampling error alone would produce? Recall Cochran's $Q$ is a weighted sum of squared deviations from the pool:

$$Q = \sum_{k=1}^{K} w_k\left(\hat\theta_k - \hat\theta\right)^2$$

Applied at the subgroup level, the total heterogeneity splits into two pieces — variation *within* subgroups and variation *between* them:

$$Q_{\text{total}} = Q_{\text{within}} + Q_{\text{between}}, \qquad Q_{\text{between}} = \sum_{g=1}^{G} w_g\left(\hat\mu_g - \hat\theta\right)^2$$

- $\hat\mu_g$ — pooled effect of subgroup $g$; $\hat\theta$ — the overall pooled effect.
- $w_g$ — the (inverse-variance) weight of subgroup $g$, treating it as one observation.
- $Q_{\text{between}}$ is compared to a $\chi^2$ distribution with $G-1$ degrees of freedom. A large $Q_{\text{between}}$ (small $p$) says the subgroup effects differ by more than chance.

The between-groups test is an **omnibus test**: its null is that *all* subgroup effects are equal, and it fires when *any* two (or combination) differ — it does not tell you which pair.

!!! note "Simplify"
    Ignore the algebra and hold two ideas. (1) A subgroup analysis is just a second, smaller meta-analysis stacked on top of the first: pool inside each box, then treat the boxes as data points and test whether *they* scatter more than noise. (2) The single number that decides "do the subgroups really differ?" is $Q_{\text{between}}$ and its $p$-value — not whether each subgroup is individually significant. Everything else (separate vs common $\tau^2$, the weights) is bookkeeping that rarely flips the conclusion.

## Why "fixed-effects (plural)" — and why it is *not* Chapter 4's fixed-effect model

This naming trips everyone. Inside each subgroup we used random effects. But at the subgroup *level* Borenstein & Higgins argue the subgroups are usually **fixed levels of a characteristic**, not a random sample from some "universe of subgroups." Employment status is *employed* / *unemployed* — those are the only two levels, exhaustive, nothing to generalize beyond. So there are **several** true effects (one per subgroup — the "plural"), but the levels are **fixed** (not random draws). Here "fixed" means *"not random"*, whereas in Chapter 4 "fixed effect" meant *"one common effect."* Same word, different job — do not confuse the two. Because the model mixes random effects (within) and fixed effects (between subgroups), it is equivalently a **mixed-effects model**, and — as Chapter 8 shows — a subgroup analysis is just a special case of **meta-regression** with a categorical predictor.

![Each study scatters around its subgroup's true effect, and the subgroups sit at their own fixed levels rather than being drawn from an overarching distribution.](subgroups_sep.png){ .slide }
_Visualization of the fixed-effects (plural) model, random-effects within subgroups — Fig. 7.1, *Doing Meta-Analysis with R* (Harrer et al.)._
{ .slide-cap }

One caveat the book flags: if a subgroup variable really *is* a random sample of levels — e.g. *country of origin* (Israel, Italy, Mexico, China are an arbitrary slice of ~200 countries) — then "fixed" is wrong, and you should let the model estimate between-level variance as a random effect: a **multi-level model** (Chapter 10).

## In R

You do not build any of this by hand. The whole apparatus is one argument on your existing `{meta}` object — pass the subgroup column to `update()`:

```r
# m.gen is the random-effects ThirdWave meta-analysis from Chapter 4.
# Add a subgroup split by risk of bias; the within-subgroup pooling
# stays random-effects because m.gen was random-effects.
update(m.gen, subgroup = RiskOfBias, tau.common = FALSE)
```

The output grows a `Results for subgroups` block ($\hat\mu_g$ per subgroup) and a `Test for subgroup differences` block ($Q_{\text{between}}$). The next two lessons dig into reading that output and the traps around it.

!!! tip "▶ Verifying a meta-analysis"
    - **The decision hinges on $Q_{\text{between}}$, nothing else.** If a review claims "the effect differs by subgroup," find the between-groups $Q$-test and its $p$-value. No $Q_{\text{between}}$ reported → the difference claim is unsupported; ask for it.
    - **"Significant in A, not in B" is not a subgroup difference.** Two subgroups can each be individually significant (or one significant, one not) with *no* significant difference between them. Only $Q_{\text{between}}$ tests the difference — challenge any moderation claim built on comparing within-subgroup significance.
    - **Were the subgroups pre-declared?** Subgroup splits must be defined *a priori* (Chapter 1.4.2). A split that appears only in the results, chosen because it "came out," is a post-hoc fishing expedition — flag it.
    - **Fixed levels or a random sample?** If the subgroup variable is really an arbitrary slice (country, clinic, brand), the fixed-effects (plural) model is the wrong tool; a multi-level model is called for.

Next: the **limitations and pitfalls** — why this test is so often underpowered, and the cardinal errors that turn a subgroup analysis into an over-claim.


<div class="ep-nav" markdown>

[← Drapery Plots](../chapter-6/drapery-plots.md){ .md-button }

[Limitations & Pitfalls of Subgroup Analyses →](../chapter-7/limitations-of-subgroup-analyses.md){ .md-button }

</div>
