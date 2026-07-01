---
summary: '<p>The netmeta package fits a network meta-analysis inside the familiar frequentist world of z-values, confidence intervals and p-values.</p><span class="toc-summary__sub">Key ideas</span><p class="toc-summary__chips">graph-theoretical · electrical networks · observed · design matrix · true treatment effects · not have full rank</p><span class="toc-summary__sub">Key formula</span><div class="toc-summary__math"><span class="arithmatex">\(\boldsymbol{\hat\theta} = \boldsymbol{X}\,\boldsymbol{\theta}_{\text{treat}} + \boldsymbol{\epsilon}, \qquad \epsilon_m \sim \mathcal{N}(0, \sigma_m^2)\)</span></div>'
---
# Frequentist Network Meta-Analysis (netmeta)

> **Chapter 12 · Network Meta-Analysis** · _AI-generated study companion to Harrer, Cuijpers, Furukawa & Ebert's *Doing Meta-Analysis with R* — not authoritative; trust the book._

<div class="ep-nav" markdown>

[← What Are Network Meta-Analyses? Direct & Indirect Evidence](../chapter-12/what-are-network-meta-analyses.md){ .md-button }

[Bayesian Network Meta-Analysis →](../chapter-12/bayesian-network-meta-analysis.md){ .md-button }

</div>

The `{netmeta}` package fits a network meta-analysis inside the familiar frequentist world of $z$-values, confidence intervals and $p$-values. Its engine borrows **graph-theoretical** techniques built for **electrical networks** (Rücker 2012) — treatments are nodes, comparisons resistors, and evidence "flows" through the network like current. You never touch that machinery; you hand `{netmeta}` a table of pre-calculated comparisons and read off estimates, a ranking, and inconsistency diagnostics. This lesson runs the book's worked example on `TherapyFormats` — 182 trials comparing delivery formats of CBT for depression, effects as SMDs.

## The graph-theoretical model

Collect every pairwise comparison across all $K$ trials into a vector $\boldsymbol{\hat\theta} = (\hat\theta_1, \dots, \hat\theta_M)$. `{netmeta}` models it as:

$$\boldsymbol{\hat\theta} = \boldsymbol{X}\,\boldsymbol{\theta}_{\text{treat}} + \boldsymbol{\epsilon}, \qquad \epsilon_m \sim \mathcal{N}(0, \sigma_m^2)$$

- $\boldsymbol{\hat\theta}$ — the vector of $M$ **observed** comparison effect sizes.
- $\boldsymbol{X}$ — the $m \times n$ **design matrix**: one row per comparison, one column per treatment. A comparison is coded as a $+1$ and a $-1$ in the columns of the two treatments it involves, zeros elsewhere.
- $\boldsymbol{\theta}_{\text{treat}}$ — the vector of $n$ **true treatment effects**. *This is what we want* — estimate it and you can rank every treatment.
- $\boldsymbol{\epsilon}$ — sampling errors, each a normal draw with variance $\sigma_m^2$.

!!! note "Simplify"
    The obvious move — solve for $\boldsymbol{\theta}_{\text{treat}}$ by least squares — fails, because $\boldsymbol{X}$ does **not have full rank**. In a network of $n$ treatments there are at most $n-1$ *independent* comparisons (any further column is a linear combination of the others — treatment D's column is A, B, C recombined). So the model is **overparameterised**: $n$ unknowns, only $n-1$ independent equations, and $\boldsymbol{X}$ is not invertible. `{netmeta}` fixes this with a **Moore–Penrose pseudoinverse**, which yields a valid weighted-least-squares fit despite the rank deficiency. It also corrects **multi-arm studies** — a 3-arm trial contributes correlated comparisons (one arm is reused), which would otherwise fake extra precision — and, exactly as in the random-effects model, it can add a between-study variance $\hat\tau^2$ to each comparison's variance ($s_m^2 + \hat\tau^2$), here estimated by a DerSimonian–Laird adaptation.

Heterogeneity is repackaged as **inconsistency**: the network's $I^2 = \max\!\big((Q_{\text{total}} - \text{d.f.})/Q_{\text{total}},\ 0\big)$, with $\text{d.f.} = (\sum_{k} p_k - 1) - (n-1)$ ($p_k$ = conditions in study $k$, $n$ = treatments). Read it as *how much the network disagrees with itself*, not just within-study scatter.

## Fitting the model

Feed `netmeta` the contrast-level columns directly:

```r
library(netmeta)
data(TherapyFormats)   # from {dmetar}; TE, seTE, treat1, treat2, author

m.netmeta <- netmeta(TE = TE, seTE = seTE,     # effect sizes + their SEs (pre-calculated)
                     treat1 = treat1,          # first treatment of each comparison
                     treat2 = treat2,          # second treatment
                     studlab = author,         # study label — REQUIRED to detect multi-arm trials
                     data = TherapyFormats,
                     sm = "SMD",               # effect metric
                     fixed = TRUE, random = FALSE,  # start with fixed effect (we will revisit)
                     reference.group = "cau")  # "care as usual" as the anchor
summary(m.netmeta)
```

The output's core is the treatment estimate table — every format versus `cau`:

```text
## Number of studies: k = 182; treatments: n = 7; comparisons: m = 184; designs: d = 17
##         SMD             95%-CI      z  p-value
## grp -0.5767 [-0.6310; -0.5224] -20.81 < 0.0001
## gsh -0.3940 [-0.4588; -0.3292] -11.92 < 0.0001
## ind -0.6403 [-0.6890; -0.5915] -25.74 < 0.0001
## tel -0.5134 [-0.6078; -0.4190] -10.65 < 0.0001
## ush -0.1294 [-0.2149; -0.0439]  -2.97   0.0030
## wlc  0.2584 [ 0.2011;  0.3157]   8.84 < 0.0001
##
## tau^2 = 0.26; I^2 = 89.6% [88.3%; 90.7%]
## Tests of heterogeneity / inconsistency:
##                       Q d.f.  p-value
## Total           1696.84  177 < 0.0001
## Within designs  1595.02  165 < 0.0001
## Between designs  101.83   12 < 0.0001
```

An $I^2$ of **89.6%** is a loud warning that a fixed-effect model was **not** appropriate. The last block splits total $Q$ into **within-design** heterogeneity (studies with the same set of arms disagreeing) and **between-design** inconsistency (different designs disagreeing) — both significant. `decomp.design(m.netmeta)` confirms it: under the **full design-by-treatment interaction random-effects model**, between-design $Q$ collapses from 101.83 to 3.82 ($p = 0.986$) — heterogeneity, once modelled as random, absorbs most of the apparent inconsistency. In practice you re-fit with `random = TRUE`; every step below applies unchanged.

## Reading the network

`netgraph(m.netmeta, labels = long.labels)` draws the network. Edge **thickness** encodes how many trials informed each comparison; the shaded triangle is the one multi-arm trial (Breiman: guided self-help, individual, wait-list).

![Network graph of seven CBT delivery formats; edge thickness shows comparison frequency, a shaded triangle marks the multi-arm trial.](unnamed-chunk-363-1.png){ .slide }
_Network graph, `TherapyFormats` — Fig. 12.x, *Doing Meta-Analysis with R* (Harrer et al.)._
{ .slide-cap }

`direct.evidence.plot(m.netmeta)` (`{dmetar}`) shows what fraction of each estimate is direct vs indirect, plus **mean path length** — **> 2 means interpret that comparison with particular caution** (König et al. 2013). The **league table** of all pairwise estimates lives in `m.netmeta$TE.fixed` (or `netleague()`, whose upper triangle holds direct-only pools, lower triangle the full network estimates).

## Ranking — P-scores

The headline question — *which format is best?* — is answered by `netrank` using **P-scores**: the mean certainty a treatment beats a randomly chosen competitor, averaged over all competitors (mathematically equivalent to the Bayesian **SUCRA** score of the next lesson).

```r
netrank(m.netmeta, small.values = "good")  # negative SMD = benefit here
```
```text
##     P-score
## ind  0.9958
## grp  0.8184
## tel  0.6837
## gsh  0.5022
## ush  0.3331
## cau  0.1669
## wlc  0.0000
```

Individual therapy tops the ranking; wait-list sits at zero. But **do not read the top of a ranking as "the winner"** — P-scores hide uncertainty. The forest plot against `cau` shows why: several formats deliver substantial benefit and their intervals **overlap**.

![Forest plot of each format versus care-as-usual; several intervals overlap, blurring a single winner.](unnamed-chunk-373-1.png){ .slide }
_Treatment forest plot vs. care-as-usual — Fig. 12.x, *Doing Meta-Analysis with R* (Harrer et al.)._
{ .slide-cap }

## Checking consistency

**Net heat plot** (`netheat`): a design-by-design heatmap. Grey box size = how important a design (column) is for estimating another (row); background colour = inconsistency, **deep red = strong inconsistency**, blue = mutual support. Under the fixed-effect model red blocks cluster upper-left; `netheat(m.netmeta, random = TRUE)` makes the dark red vanish — visual evidence that random-effects is the right model.

![Two net heat plots side by side in the book: red inconsistency blocks under the fixed-effect model, largely gone under random effects.](heat_random_col_sep.png){ .slide }
_Net heat plot (random-effects) — Fig. 12.x, *Doing Meta-Analysis with R* (Harrer et al.)._
{ .slide-cap }

**Node splitting** (`netsplit`) does it per comparison via back-calculation, reporting `direct`, `indir.` and `nma` estimates plus a `Diff` and its $p$-value; **any $p < 0.05$ flags direct–indirect disagreement** for that edge. Finally, `funnel(..., method.bias = "linreg")` builds a **comparison-adjusted funnel plot** for a *specific* publication-bias hypothesis (e.g. novel-beats-old); on these data it is symmetric and Egger's test is non-significant ($p = 0.402$).

!!! tip "▶ Verifying a meta-analysis"
    - **Fixed effect with a high network $I^2$?** $I^2 = 89.6\%$ under a fixed-effect NMA is a contradiction — challenge it and demand the random-effects re-fit.
    - **Between-design $Q$ significant, but ignored?** That *is* the inconsistency term. If it is significant and the authors still report the network estimate without a `decomp.design` / net-heat / node-split follow-up, push back.
    - **Ranking sold without uncertainty.** A P-score of 0.996 is not "proven best." Check whether the top treatments' confidence intervals overlap on the forest plot before accepting a winner (Mbuagbaw et al. 2017).
    - **Mean path length > 2** for the key comparison → its estimate leans on long indirect chains; treat it cautiously.
    - **Multi-arm trials without a shared `studlab`.** If arms of one trial carry different study labels, `netmeta` cannot correct their correlation and precision is overstated — verify multi-arm studies share exactly one name.

Next: the same analysis re-cast in the Bayesian framework with `{gemtc}` — MCMC, credible intervals, SUCRA and rankograms.


<div class="ep-nav" markdown>

[← What Are Network Meta-Analyses? Direct & Indirect Evidence](../chapter-12/what-are-network-meta-analyses.md){ .md-button }

[Bayesian Network Meta-Analysis →](../chapter-12/bayesian-network-meta-analysis.md){ .md-button }

</div>
