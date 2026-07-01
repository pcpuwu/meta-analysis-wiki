---
summary: '<p>The frequentist and Bayesian approaches to network meta-analysis aim at the same target — estimate every treatment&#x27;s effect, then rank them — and on a well-powered net…</p><span class="toc-summary__sub">Key ideas</span><p class="toc-summary__chips">same answer · credible intervals · prior · likelihood · posterior · uninformative priors</p><span class="toc-summary__sub">Key formulas</span><div class="toc-summary__math"><span class="arithmatex">\(P(\boldsymbol{\theta} \mid \boldsymbol{Y}) \propto P(\boldsymbol{Y} \mid \boldsymbol{\theta}) \times P(\boldsymbol{\theta})\)</span><span class="arithmatex">\(\hat\theta_{k\text{,A,B}} \sim \mathcal{N}(\theta_{k\text{,A,B}},\ \sigma_k^2), \qquad \theta_{k\text{,A,B}} \sim \mathcal{N}(\theta_{\text{A,B}},\ \tau^2)\)</span></div>'
---
# Bayesian Network Meta-Analysis

> **Chapter 12 · Network Meta-Analysis** · _AI-generated study companion to Harrer, Cuijpers, Furukawa & Ebert's *Doing Meta-Analysis with R* — not authoritative; trust the book._

<div class="ep-nav" markdown>

[← Frequentist Network Meta-Analysis (netmeta)](../chapter-12/frequentist-network-meta-analysis.md){ .md-button }

<span></span>

</div>

The frequentist and Bayesian approaches to network meta-analysis aim at the same target — estimate every treatment's effect, then rank them — and on a well-powered network give the **same answer** (Shim et al. 2019). What differs is philosophy and plumbing. The Bayesian route, in `{gemtc}`, starts from a prior belief about the effects, updates it with the trial data, and returns a full posterior *distribution* for every quantity. So you get **credible intervals** (CrI) rather than confidence intervals, and — usefully for ranking — a direct probability that each treatment is best. This lesson stays conceptual; the mechanics mirror the frequentist pipeline.

## Bayes' theorem, in one line

Everything rests on updating a prior with data:

$$P(\boldsymbol{\theta} \mid \boldsymbol{Y}) \propto P(\boldsymbol{Y} \mid \boldsymbol{\theta}) \times P(\boldsymbol{\theta})$$

- $P(\boldsymbol{\theta})$ — the **prior**: what we believe about the parameters $\boldsymbol{\theta}$ (effects, heterogeneity) *before* seeing data.
- $P(\boldsymbol{Y} \mid \boldsymbol{\theta})$ — the **likelihood**: how probable the observed data $\boldsymbol{Y}$ is under those parameters.
- $P(\boldsymbol{\theta} \mid \boldsymbol{Y})$ — the **posterior**: the updated belief, combining prior and data. This is the result.

`{gemtc}` uses **uninformative priors** by default — so wide they barely influence the answer, letting the data speak. The catch is computational: the posterior has no closed form, so it is *simulated* by **Markov Chain Monte Carlo** (MCMC, Gibbs sampling via **JAGS**) — which is why convergence checking (below) is required, not optional.

## The hierarchical model

The Bayesian NMA is the Chapter-4 random-effects model rewritten as a two-level hierarchy — and, crucially, it extends to networks *without modification* (Dias et al. 2013). For a comparison of A vs B in study $k$:

$$\hat\theta_{k\text{,A,B}} \sim \mathcal{N}(\theta_{k\text{,A,B}},\ \sigma_k^2), \qquad \theta_{k\text{,A,B}} \sim \mathcal{N}(\theta_{\text{A,B}},\ \tau^2)$$

- $\hat\theta_{k\text{,A,B}}$ — the effect observed in study $k$ (the likelihood level).
- $\theta_{k\text{,A,B}}$ — that study's *true* A-vs-B effect, drawn from an overarching distribution.
- $\theta_{\text{A,B}}$ — the network's mean A-vs-B effect, itself defined as the difference of each treatment's effect against a common reference; $\tau^2$ is the between-study heterogeneity.

!!! note "Simplify"
    The only genuinely new wrinkle over a pairwise Bayesian meta-analysis is **multi-arm studies**. A trial with several arms produces *correlated* effects (they share a reference arm), so `{gemtc}` models them as a single draw from a **multivariate normal** whose covariance is built from $\tau^2$ (diagonal $\tau^2$, off-diagonal $\tau^2/2$). You never specify this — the package assembles it from the data structure. Priors on $\mu$ and $\tau^2$ are likewise chosen automatically.

## The pipeline

The `{gemtc}` workflow is a short chain, each step one function:

```r
library(gemtc)
# Data reshaped to one row per treatment ARM; reference arm has NA in diff/std.err
network <- mtc.network(data.re = TherapyFormatsGeMTC$data,
                       treatments = TherapyFormatsGeMTC$treat.codes)

model <- mtc.model(network,
                   likelihood = "normal", link = "identity",  # for SMD outcomes
                   linearModel = "random",   # heterogeneity was high — use random effects
                   n.chain = 4)              # run 4 Markov chains

mcmc2 <- mtc.run(model, n.adapt = 5000, n.iter = 1e5, thin = 10)
```

`n.adapt` is the **burn-in** — early, unreliable iterations, discarded; `n.iter` is the kept iterations; `thin` keeps every 10th to save memory. The book runs a deliberately under-cooked `mcmc1` (`n.adapt = 50, n.iter = 1000`) alongside the well-tuned `mcmc2` to show what non-convergence looks like.

## Convergence — do not skip

MCMC results are only trustworthy if the chains **converged**. Three checks:

- **Trace plot** (`plot(mcmc)`): the four chains should look like a stable, fuzzy horizontal band with no long-term drift. `mcmc1` shows a trend between its first and second halves (bad); `mcmc2` shows rapid up-down noise around a flat level (good).
- **Posterior density**: should approach a smooth bell curve — `mcmc2`'s does, `mcmc1`'s is still ragged.
- **Gelman–Rubin** (`gelman.plot`, `gelman.diag`): the **Potential Scale Reduction Factor** (PSRF) compares within-chain to between-chain variance; it should shrink toward 1 and end **below 1.05**. Here `mcmc1` gives mpsrf 1.034 and `mcmc2` gives 1.0003 — both pass, but `mcmc2` is decisively better.

Consistency is checked with the **node-split** method (`mtc.nodesplit`), the Bayesian twin of `netsplit`: it reports `direct`, `indirect` and `network` estimates per comparison with a Bayesian `p.value`; **any $p < 0.05$ signals inconsistency**. On these data none do.

![Node-split forest plot: direct, indirect and network estimates line up per comparison, indicating consistency.](nodesplit_forest_sep.png){ .slide }
_Node-splitting forest plot — Fig. 12.x, *Doing Meta-Analysis with R* (Harrer et al.)._
{ .slide-cap }

## Ranking — rankograms and SUCRA

`rank.probability(mcmc2, preferredDirection = -1)` gives each treatment's probability of being rank 1, rank 2, and so on; `plot(rank, beside = TRUE)` draws a **rankogram**. Individual therapy's rank-1 bar is tallest — the same winner the frequentist P-scores found.

![Rankogram: for each treatment, bars show the probability of holding each rank; individual therapy dominates rank 1.](unnamed-chunk-411-1.png){ .slide }
_Rankogram of rank probabilities — Fig. 12.x, *Doing Meta-Analysis with R* (Harrer et al.)._
{ .slide-cap }

Those rank probabilities condense into one number, the **Surface Under the Cumulative Ranking** score:

$$\text{SUCRA}_j = \frac{\sum_{b=1}^{a-1}\text{cum}_{jb}}{a-1}$$

- $j$ — the treatment being scored; $a$ — number of competing treatments.
- $\text{cum}_{jb}$ — cumulative probability that $j$ is among the $b$ best treatments.

SUCRA is 1 for a treatment certain to be best, 0 for certain worst — the Bayesian equivalent of the P-score. Via `dmetar::sucra`, individual therapy scores 0.92, telephone 0.85, guided self-help 0.65. `{gemtc}` also supports **network meta-regression** (adding a study covariate such as risk of bias) and model comparison via the **DIC** (lower = better fit) — the Bayesian counterpart of AIC/BIC.

!!! tip "▶ Verifying a meta-analysis"
    - **No convergence evidence?** A Bayesian NMA with no trace plot, PSRF, or Gelman–Rubin reported is unverifiable — the numbers could be MCMC noise. Demand PSRF < 1.05.
    - **Too few iterations / no burn-in.** A tiny `n.adapt` or `n.iter` (like the book's `mcmc1`) gives ragged posteriors; check the settings, not just the point estimate.
    - **Priors doing the work.** Confirm priors are uninformative (or that informative priors are justified) — a narrow prior can manufacture a "significant" credible interval.
    - **SUCRA read as certainty.** SUCRA 0.92 ≠ "proven best"; pair it with the forest plot's overlapping credible intervals before ranking, exactly as with P-scores.

## Back to ranking supplements

This is the honest destination for a supplement-ranking pipeline. NMA delivers a **principled** ranking — SUCRA / P-scores from a coherent model of all the evidence, with credible intervals that expose how uncertain each rank is. That is categorically stronger than a heuristic score. A ranking that counts evidence *volume* — how many trials, how large — is a **rough proxy**: cheap, transparent, a reasonable v1, but it conflates "well-studied" with "effective" and carries no uncertainty. Given a **connected** network and a **defensible transitivity** argument (the demanding parts, from the first lesson), a real NMA is what that heuristic stands in for and should eventually be replaced by. The gate is not the statistics — `{netmeta}` and `{gemtc}` are a few function calls — it is whether the supplement trials share a common comparator densely enough, in similar enough populations, to make the ranking mean anything.

You now have the reviewer's toolkit — from a single pooled effect in Chapter 4 to ranking a whole field of treatments here — and, at every step, the red flags to challenge before you trust the number.


<div class="ep-nav" markdown>

[← Frequentist Network Meta-Analysis (netmeta)](../chapter-12/frequentist-network-meta-analysis.md){ .md-button }

<span></span>

</div>
