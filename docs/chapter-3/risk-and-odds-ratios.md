---
summary: '<p>When the outcome is binary — got the disease or didn&#x27;t, responded or didn&#x27;t, had an adverse event or didn&#x27;t — the effect size is a ratio of two chances, one for the tr…</p><span class="toc-summary__sub">Key ideas</span><p class="toc-summary__chips">binary · ratio of two chances · risk ratio · odds ratio · Risk ratio (RR) · no effect = 1</p><span class="toc-summary__sub">Key formulas</span><div class="toc-summary__math"><span class="arithmatex">\(\log \text{RR} = \log_{e}(\text{RR}) \qquad SE_{\log \text{RR}} = \sqrt{\frac{1}{a}+\frac{1}{c} - \frac{1}{a+b} - \frac{1}{c+d}}\)</span><span class="arithmatex">\(\text{OR} = \frac{a/b}{c/d} \qquad \log \text{OR} = \log_e(\text{OR}) \qquad SE_{\log \text{OR}} = \sqrt{\frac{1}{a}+\frac{1}{b}+\frac{1}{c}+\frac{1}{d}}\)</span></div>'
---
# Risk Ratios & Odds Ratios

> **Chapter 3 · Effect Sizes** · _AI-generated study companion to Harrer, Cuijpers, Furukawa & Ebert's *Doing Meta-Analysis with R* — not authoritative; trust the book._

<div class="ep-nav" markdown>

[← (Standardized) Mean Differences](../chapter-3/mean-differences.md){ .md-button }

[Incidence Rate Ratios →](../chapter-3/incidence-rate-ratios.md){ .md-button }

</div>

When the outcome is **binary** — got the disease or didn't, responded or didn't, had an adverse event or didn't — the effect size is a **ratio of two chances**, one for the treatment arm and one for the control arm. Two ratios dominate practice: the **risk ratio** and the **odds ratio**. They answer subtly different questions, they are routinely confused, and both need a log transform before they can be pooled. If your pipeline grades supplement→binary-event evidence (e.g. "does vitamin D reduce respiratory infections?"), this is the machinery it runs.

Everything starts from a $2\times2$ table: in each arm, count who had the event and who didn't.

|           | Event | No event |            |
|:----------|:-----:|:--------:|:-----------|
| Treatment | $a$   | $b$      | $n_{\text{treat}}$   |
| Control   | $c$   | $d$      | $n_{\text{control}}$ |

## The formula

**Risk ratio (RR).** A "risk" is just a proportion — the event rate in an arm. Treatment risk $= a/n_{\text{treat}}$, control risk $= c/n_{\text{control}}$, and:

$$\text{RR} = \frac{a/n_{\text{treat}}}{c/n_{\text{control}}}$$

RR is never negative; **no effect = 1** (not 0). RR $>1$ means the treatment *raises* the event rate, RR $<1$ means it *lowers* it. But same-sized effects aren't equidistant around 1: halving the risk is RR $=0.5$, while *doubling* it is RR $=2$, not $1.5$. That asymmetry means RR isn't normally distributed, so we pool the **log-risk ratio** instead:

$$\log \text{RR} = \log_{e}(\text{RR}) \qquad SE_{\log \text{RR}} = \sqrt{\frac{1}{a}+\frac{1}{c} - \frac{1}{a+b} - \frac{1}{c+d}}$$

**Odds ratio (OR).** Odds are events-to-non-events *within* an arm: $\text{Odds}_{\text{treat}} = a/b$, $\text{Odds}_{\text{control}} = c/d$. The OR divides one by the other:

$$\text{OR} = \frac{a/b}{c/d} \qquad \log \text{OR} = \log_e(\text{OR}) \qquad SE_{\log \text{OR}} = \sqrt{\frac{1}{a}+\frac{1}{b}+\frac{1}{c}+\frac{1}{d}}$$

Odds are *not* probabilities: 2 events and 1 non-event is a risk of $2/3 \approx 66\%$ but **odds of 2**. Like RR, OR centers at 1 and is log-transformed for pooling.

!!! note "Simplify"
    Both ratios sit on a lopsided scale — a 50% reduction and a 100% increase are the same *distance* from "no effect", yet look like 0.5 vs 2.0. Taking the **natural log** straightens the scale: $\log(1)=0$ becomes "no effect", reductions go negative, increases go positive, and the sampling distribution turns normal. That's why a forest plot of ratios is drawn on a **log axis** and the pooled ratio's CI is *asymmetric* around it. Pooling raw (un-logged) ratios is simply wrong.

!!! warning "An odds ratio is not a risk ratio"
    The two agree only when the event is **rare**. When events are common, the OR is *further* from 1 than the RR, so reading an OR of 0.5 as "halved the risk" overstates the benefit. The book recommends reporting RRs, or converting an OR to an RR (formula 3.34) using the control-group risk, before interpreting it.

## Worked example

!!! example "RR from a 2×2 table"
    $a=46$ events in $n_{\text{treat}}=248$; $c=77$ events in $n_{\text{control}}=251$.
    Risks: $46/248 = 0.185$ vs $77/251 = 0.307$. So $\text{RR} = 0.185/0.307 = 0.605$ — the treatment cut the event rate by ~40%. On the log scale, $\log(0.605) = -0.503$ with $SE = 0.163$.

    A different $2\times2$ ($a{=}45, b{=}98, c{=}67, d{=}76$) gives $\text{OR} = 0.521$ — note it is *not* the same number as an RR from the same counts.

## In R

```r
# --- Risk ratio ---
a <- 46; c <- 77; n_treat <- 248; n_contr <- 251
rr <- (a / n_treat) / (c / n_contr)   # risk ratio
log_rr <- log(rr)                     # log-transform before pooling
se_log_rr <- sqrt((1/a) + (1/c) - (1/n_treat) - (1/n_contr))
c(rr = rr, log_rr = log_rr, se = se_log_rr)
```
```text
## rr 0.6046292   log_rr -0.5031398   se 0.1634314
```
```r
# --- Odds ratio via {esc} ---
library(esc)
esc_2x2(grp1yes = 45, grp1no = 98,    # treatment events / non-events
        grp2yes = 67, grp2no = 76,    # control events / non-events
        es.type = "or")               # ask for the odds ratio
```
```text
##      Conversion: 2x2 table (OR) coefficient to effect size odds ratio
##     Effect Size:   0.5209
##  Standard Error:   0.2460
```

In a real pool you never log by hand — you feed `event.e, n.e, event.c, n.c` to `metabin`, which computes log-RR or log-OR (`sm = "RR"` or `"OR"`), does the pooling on the log scale, and back-transforms the result.

!!! tip "▶ Verifying a meta-analysis"
    - **OR narrated as a risk statement.** If the write-up says "the supplement made the event 48% less likely" from an OR while the event is common, the OR overstates the RR — challenge, and ask for the RR (or a conversion).
    - **Pooling on the raw ratio scale.** If CIs on the pooled ratio are *symmetric*, or a forest plot uses a linear axis, suspect the log transform was skipped. Ratios must be pooled as log-RR / log-OR.
    - **Zero cells, silently corrected.** When an arm has 0 events, the default 0.5 continuity correction can bias the estimate; the **Mantel–Haenszel** method handles zeros without it. For rare adverse events, ask which was used.
    - **Double-zero studies kept in.** Trials with 0 events in *both* arms carry no information about the ratio and are usually dropped — if one is contributing an "RR = 1", flag it.
    - **A ratio with no baseline.** RR $=0.5$ could be 40%→20% or 0.004%→0.002%. A ratio alone hides the *absolute* change — ask for the control-arm event rate before calling an effect practically important.

Next: what to do when the *timing* of events matters — **incidence rate ratios** and person-time.


<div class="ep-nav" markdown>

[← (Standardized) Mean Differences](../chapter-3/mean-differences.md){ .md-button }

[Incidence Rate Ratios →](../chapter-3/incidence-rate-ratios.md){ .md-button }

</div>
