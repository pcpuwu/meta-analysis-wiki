---
summary: '<p>Once a three-level model is fitted, you usually ask the same follow-up you ask of any meta-analysis: does the effect differ by some characteristic? Does the supplement…</p><span class="toc-summary__sub">Key ideas</span><p class="toc-summary__chips">moderator · without dismantling the nesting · meta-regression · three-level mixed-effects model · intercept · regression weight</p><span class="toc-summary__sub">Key formula</span><div class="toc-summary__math"><span class="arithmatex">\(\hat\theta_{ij} = \theta + \beta x_i + \zeta_{(2)ij} + \zeta_{(3)j} + \epsilon_{ij}\)</span></div>'
---
# Subgroup Analyses in Three-Level Models

> **Chapter 10 · "Multilevel" Meta-Analysis** · _AI-generated study companion to Harrer, Cuijpers, Furukawa & Ebert's *Doing Meta-Analysis with R* — not authoritative; trust the book._

<div class="ep-nav" markdown>

[← Fitting Three-Level Models in R](../chapter-10/three-level-models-in-r.md){ .md-button }

[Power in Meta-Analysis: Fixed & Random Effects →](../chapter-14/power-in-meta-analysis.md){ .md-button }

</div>

Once a three-level model is fitted, you usually ask the same follow-up you ask of any meta-analysis: *does the effect differ by some characteristic?* Does the supplement work better at a higher dose? Does the radiation–mutation correlation depend on exposure level? Here you add a **moderator** to the model **without dismantling the nesting** that protects you from dependent effect sizes. It is a one-argument change to `rma.mv`, but reading the output takes care — it comes back in *regression* form, not as tidy per-group pooled effects.

## Subgroups are just moderators in disguise

The book already established (Chapter 8) that a subgroup analysis is really a **meta-regression** with a dummy-coded predictor. The same identity holds one level up. Add a regression term to the three-level model and you get a **three-level mixed-effects model**:

$$\hat\theta_{ij} = \theta + \beta x_i + \zeta_{(2)ij} + \zeta_{(3)j} + \epsilon_{ij}$$

- $\theta$ — the **intercept**: the model's effect when the predictor $x$ is at its reference/zero value.
- $\beta$ — the **regression weight**: how much the effect shifts per unit change in $x$. With a dummy $x$ this is the gap between subgroups; with a continuous $x$ it is a slope (a three-level meta-regression).
- $x_i$ — the **predictor** (moderator) for effect size $i$.
- $\zeta_{(2)ij}$, $\zeta_{(3)j}$, $\epsilon_{ij}$ — the **same three variance layers as before**: within-cluster heterogeneity (level 2), between-cluster heterogeneity (level 3), sampling error (level 1). The crucial part: bolting on a moderator does **not** flatten the model. The nesting — and both $\tau^2$ estimates — stay in place, so a study's multiple effect sizes remain properly dependent while you test the moderator.

## In R: the `mods` argument

You specify the moderator with `mods`, a formula starting with `~` followed by the predictor name. In the `Chernobyl` data, `radiation` labels each effect's overall exposure level (low / medium / high) — the natural thing to test:

```r
mod.model <- rma.mv(yi = z, V = var.z,
                    slab = author, data = Chernobyl,
                    random = ~ 1 | author/es.id,   # nesting UNCHANGED — still three levels
                    test = "t", method = "REML",
                    mods = ~ radiation)             # add the moderator

summary(mod.model)
```

Everything about the random-effects structure (`random`, `test`, `method`) is identical to the plain three-level fit — you only add `mods = ~ radiation`. For multiple moderators, extend the formula: `mods = ~ var1 + var2`.

```text
## Test of Moderators (coefficients 2:3):
## F(df1 = 2, df2 = 28) = 0.4512, p-val = 0.6414
##
## Model Results:
##                 estimate    se   tval  pval  ci.lb ci.ub
## intrcpt             0.58  0.36   1.63  0.11  -0.14  1.32
## radiationlow       -0.19  0.40  -0.48  0.63  -1.03  0.63
## radiationmedium     0.20  0.54   0.37  0.70  -0.90  1.31
```

## Reading the output — the omnibus test first

The single most important line is **`Test of Moderators`** — an omnibus $F$-test asking "taken together, does `radiation` explain any of the effect?" Here $F_{2,28} = 0.45$, $p = 0.64$ — **no significant difference between exposure subgroups.** Read this before the individual rows; scanning per-coefficient p-values is no substitute for the joint test, especially for a categorical moderator spanning several coefficients.

## Reading the coefficients — they are regression terms, not group means

The `Model Results` are in a **meta-regression framing**, so you **cannot read a subgroup's pooled effect straight off the `estimate` column** — a real trap. The rows are relative to a reference category:

- `intrcpt` = **0.58** is the effect for the *reference* group. Here that is the **high** radiation group (R drops one dummy level into the intercept), so the high-exposure effect is $z = 0.58$.
- `radiationlow` = **−0.19** is the *difference* from the reference, not the low-group effect. To get the low group's effect you **add**: $z_{\text{low}} = 0.58 - 0.19 = 0.39$.
- `radiationmedium` = **+0.20** likewise gives $z_{\text{medium}} = 0.58 + 0.20 = 0.78$.

So the per-group effects are $z = 0.58$ (high), $0.39$ (low), $0.78$ (medium) — but since the omnibus test was non-significant, these differences are not statistically distinguishable.

## Reporting a three-level moderator model

The book is specific about what to report, and it doubles as your reviewer checklist. Alongside the pooled effect, quote the **variance components** — preferring $\tau^2_{\text{Level 3}}$ / $\tau^2_{\text{Level 2}}$ over `rma.mv`'s $\sigma^2_1$ / $\sigma^2_2$ labels, since $\tau^2$ makes clear these are heterogeneity variances of true effects. Add the multilevel $I^2$ values, and report the likelihood-ratio test from any model comparison. The book's write-up:

!!! example "How the book reports it"
    "The pooled correlation based on the three-level meta-analytic model was $r = 0.48$ (95% CI: 0.25–0.66; $p < 0.001$). The estimated variance components were $\tau^2_{\text{Level 3}} = 0.179$ and $\tau^2_{\text{Level 2}} = 0.119$. This means that $I^2_{\text{Level 3}} = 58.22\%$ of the total variation can be attributed to between-cluster, and $I^2_{\text{Level 2}} = 31.86\%$ to within-cluster heterogeneity. The three-level model provided a significantly better fit than a two-level model with level-3 heterogeneity constrained to zero ($\chi^2_1 = 16.10$; $p < 0.001$)."

Notice everything is present: pooled effect, **both** $\tau^2$s, the $I^2$ split, and the model-comparison test. A three-level result missing any of these is under-reported.

!!! note "Simplify"
    A three-level subgroup analysis = a three-level model + one moderator column. The nesting keeps guarding against dependent effect sizes; the moderator asks whether a study characteristic shifts the effect. Judge it in two reads: (1) the **omnibus `Test of Moderators`** — is there any subgroup difference at all? (2) reconstruct each group's effect by **adding its coefficient to the intercept** — never read a subgroup mean directly off the table.

!!! tip "▶ Verifying a meta-analysis"
    - **Did the omnibus test come first?** A moderator claim must rest on the `Test of Moderators` $F$-test, not on one cherry-picked significant dummy coefficient. If a paper trumpets "the low-dose subgroup was significant" while the omnibus $p$ is non-significant, challenge it.
    - **Were subgroup effects read off correctly?** Coefficients are *differences from the reference group*, not group effects. If reported subgroup means equal the raw `estimate` values (e.g. someone reported the low group as −0.19), the interpretation is wrong — they forgot to add the intercept.
    - **Did the nesting survive?** Confirm `random = ~ 1 | cluster/effect` is still present in the moderator model. If someone "ran a subgroup analysis" by splitting the data and pooling each subgroup with a flat two-level model, the dependence protection was thrown away — the subgroup CIs are too narrow.
    - **Are both variance components still reported?** A moderator model should still quote $\tau^2_{\text{Level 2}}$ and $\tau^2_{\text{Level 3}}$; adding a moderator does not excuse dropping them.
    - **Beware few clusters.** Subgroup tests here lean on the number of level-3 clusters (studies), not the number of effect sizes. Many effect sizes but few studies (a common supplement-trial pattern) means low power and wide moderator CIs — do not over-read a null moderator test as "no effect of dose."

That closes the core three-level toolkit; the chapter's remaining sections harden it further against complex within-study dependence with robust variance estimation and the CHE model.


<div class="ep-nav" markdown>

[← Fitting Three-Level Models in R](../chapter-10/three-level-models-in-r.md){ .md-button }

[Power in Meta-Analysis: Fixed & Random Effects →](../chapter-14/power-in-meta-analysis.md){ .md-button }

</div>
