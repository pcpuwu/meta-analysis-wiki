---
summary: '<p>Two loose ends both bite in supplement meta-analyses. The first is communication: a pooled Hedges&#x27; g = 0.35 is meaningless to a patient or a founder deciding what to s…</p><span class="toc-summary__sub">Key ideas</span><p class="toc-summary__chips">communication · number needed to treat · structure · binary · experimental group event rate · control group event rate</p><span class="toc-summary__sub">Key formulas</span><div class="toc-summary__math"><span class="arithmatex">\(n_{\text{pooled}} = n_1 + n_2 \qquad\qquad m_{\text{pooled}} = \frac{n_1 m_1 + n_2 m_2}{n_1 + n_2}\)</span><span class="arithmatex">\(SD_{\text{pooled}} = \sqrt{\frac{(n_1-1)SD_1^{2} + (n_2-1)SD_2^{2} + \dfrac{n_1 n_2}{n_1+n_2}\left(m_1^{2}+m_2^{2}-2m_1 m_2\right)}{n_1+n_2-1}}\)</span></div>'
---
# Number Needed to Treat & Multi-Arm Studies

> **Chapter 17 · Effect Size Calculation & Conversion** · _AI-generated study companion to Harrer, Cuijpers, Furukawa & Ebert's *Doing Meta-Analysis with R* — not authoritative; trust the book._

<div class="ep-nav" markdown>

[← From p-Values and χ² Tests](../chapter-17/from-p-values-and-chi-square.md){ .md-button }

[What Are Network Meta-Analyses? Direct & Indirect Evidence →](../chapter-12/what-are-network-meta-analyses.md){ .md-button }

</div>

Two loose ends both bite in supplement meta-analyses. The first is **communication**: a pooled Hedges' $g = 0.35$ is meaningless to a patient or a founder deciding what to stock. The **number needed to treat** (NNT) restates it as "how many people must take the supplement for *one* extra good outcome (or one avoided bad one)" — intuitive, but easy to compute wrongly. The second is **structure**: many trials have more than two arms (low-dose, high-dose, placebo), and entering each dose-vs-placebo comparison as a separate "study" **double-counts the shared placebo group** — a unit-of-analysis error that fakes precision.

## Number needed to treat

For **binary** outcomes the NNT is simply the inverse of the absolute risk difference:

$$\text{NNT} = \left(p_{e_{\text{treat}}} - p_{e_{\text{control}}}\right)^{-1}$$

- $p_{e_{\text{treat}}}$ — the proportion with the event in the treatment arm, the **experimental group event rate** (EER); $p_{e_{\text{control}}}$ — the same in the control arm, the **control group event rate** (CER). These are the identical "risks" that build a risk ratio. *When to use:* directly on binary data. The key fact: NNT depends on the **baseline risk** (CER) — the same relative effect gives a very different NNT in a high-risk vs a low-risk population.

Converting a **continuous** effect (SMD or $g$) to an NNT is harder and there are two methods:

- **Kraemer & Kupfer** — derives the NNT from an **area under the curve** (the probability a treated patient does better than a control patient) and needs **no extra information** beyond the effect size. Convenient, but it implicitly assumes a control risk.
- **Furukawa & Leucht** — uses the **CER** (or a reasonable estimate of it) and has been shown to estimate the true NNT better. *Whenever you can supply a plausible CER, prefer Furukawa.*

!!! warning "NNT can't go into the pool — only come out of it"
    You cannot compute a reliable standard error or CI for an NNT, so an NNT **cannot be used as the effect size in a meta-analysis**. Always pool on another measure (RR, OR, SMD) first, then convert the *pooled* result to an NNT for reporting. An analysis that meta-analyses NNTs directly is doing it backwards.

## Pooling multi-arm studies

When a trial has two arms you want to combine into one (e.g. two active doses vs a shared control, or two subgroups), pool their means and SDs *before* computing the effect, using:

$$n_{\text{pooled}} = n_1 + n_2 \qquad\qquad m_{\text{pooled}} = \frac{n_1 m_1 + n_2 m_2}{n_1 + n_2}$$

$$SD_{\text{pooled}} = \sqrt{\frac{(n_1-1)SD_1^{2} + (n_2-1)SD_2^{2} + \dfrac{n_1 n_2}{n_1+n_2}\left(m_1^{2}+m_2^{2}-2m_1 m_2\right)}{n_1+n_2-1}}$$

- $n_i, m_i, SD_i$ — the sample size, mean, and SD of arm $i$. *What it's telling us:* $m_{\text{pooled}}$ is the ordinary sample-size-weighted mean, but $SD_{\text{pooled}}$ is **not** just a weighted SD — the last term ($m_1^2 + m_2^2 - 2m_1 m_2 = (m_1-m_2)^2$) adds back the spread created by the two arms having *different means*, so combining arms that differ widely correctly widens the pooled SD. `pool.groups` (in **{dmetar}**) applies exactly this. You then use the single pooled arm against the control, so the shared control is counted once.

A related tool for **dependent pre-calculated effect sizes** within a study or cluster is `escalc` + `aggregate` in **{metafor}**, which collapses several effects to one but requires you to *assume* a within-study correlation `rho` (typically unknown).

## Worked example

!!! example "g → NNT, with and without a CER"
    For a pooled effect of $d = 0.245$: `NNT(d = 0.245)` uses Kraemer & Kupfer and returns $\approx 7.27$ — about seven treated per extra good outcome. Supplying a baseline risk, `NNT(d = 0.245, CER = 0.35)` switches to Furukawa & Leucht and returns $\approx 10.6$. Same effect size, materially different NNT — the whole gap comes from the assumed control risk, which is why you must justify the CER you plug in.

!!! example "Pooling two arms"
    Two arms of $n=50$ each, means $3.5$ and $4$, SDs $3$ and $3.8$: `pool.groups(...)` returns $N_{\text{pooled}} = 100$, $m_{\text{pooled}} = 3.75$, $SD_{\text{pooled}} = 3.42$ — one combined arm to compare against the study's control, instead of two overlapping comparisons.

## In R

```r
library(meta)
data(Olkin1995)

# NNT straight from a binary meta-analysis object
m.b <- metabin(ev.exp, n.exp, ev.cont, n.cont, data = Olkin1995, sm = "RR")
nnt(m.b)   # prints NNT at the min, mean, and max CER in the data

# For a metagen RR/OR model you must state the assumed control risk:
nnt(m.gen_bin, p.c = 0.1)   # CER = 0.1

library(dmetar)
NNT(d = 0.245)             # Kraemer & Kupfer (no CER needed)
NNT(d = 0.245, CER = 0.35) # Furukawa & Leucht (uses the CER)

# Pool two arms into one before computing an effect (avoids double-counting control)
pool.groups(n1 = 50, n2 = 50, m1 = 3.5, m2 = 4, sd1 = 3, sd2 = 3.8)
```

```text
## Number needed to treat (random effects model):
##      RR    p.c    NNTB             95%-CI
##  0.7694 0.1440 30.1139 [24.0662; 41.3519]
##  0.7694 0.3750 11.5641 [ 9.2417; 15.8796]
```

`nnt` on a `metabin` object reports the NNT at the **minimum, mean, and maximum** CER observed in the data — the mean-CER line is the "typical" NNT usually reported, but notice how the NNT more than doubles across the CER range (from ~30 down to ~12). With a `metagen` RR/OR model there is no data CER to read, so you must pass `p.c` yourself. `pool.groups` returns `Mpooled`, `SDpooled`, `Npooled`, which then feed a single `metacont`/`esc` comparison.

!!! tip "▶ Verifying a meta-analysis"
    - **NNT from the wrong baseline risk.** An NNT is only as meaningful as the CER behind it. If a supplement's NNT was computed with a CER borrowed from a sicker or healthier population than the target, it's misleading — check that `p.c` (or the Furukawa CER) matches a defensible baseline for the population being advised.
    - **A single NNT quoted without its CER range.** Because NNT swings with baseline risk, a lone "NNT = 12" hides that assumption. Ask for the CER used and ideally the NNT across a plausible CER range.
    - **NNT used as the pooling metric.** NNTs have no reliable SE, so they can't be meta-analysed. If the analysis pooled NNTs (rather than pooling RR/OR/SMD and converting afterward), reject it.
    - **Kraemer–Kupfer where a CER was available.** If a credible baseline risk exists but the analyst used the no-CER method, flag it — Furukawa & Leucht is the more accurate choice when a CER can be supplied.
    - **Shared control double-counted.** In a multi-arm supplement trial, each active arm entered as its own row against the *same* placebo group inflates the placebo's contribution and fakes precision. Confirm the arms were combined (`pool.groups`) or otherwise handled — the placebo $n$ should appear once, not once per comparison.
    - **`aggregate` with an invented `rho`.** If dependent effects were aggregated in {metafor}, check what within-study correlation was assumed; a convenient `rho` guess propagates into every aggregated variance.

That closes the effect-size toolkit: with means, tests, $p$-values, $\chi^2$, NNTs, and multi-arm pooling all convertible to a common scale, no reportable study needs to be dropped — but every conversion is an assumption to audit.


<div class="ep-nav" markdown>

[← From p-Values and χ² Tests](../chapter-17/from-p-values-and-chi-square.md){ .md-button }

[What Are Network Meta-Analyses? Direct & Indirect Evidence →](../chapter-12/what-are-network-meta-analyses.md){ .md-button }

</div>
