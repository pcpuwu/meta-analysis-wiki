---
summary: '<p>Risk and odds ratios count how many events happened in each arm — but they ignore when and for how long.</p><span class="toc-summary__sub">Key ideas</span><p class="toc-summary__chips">person-time · incidence rate · incidence rate ratio (IRR) · unequal or long follow-up · log-transformed · event.e, time.e, event.c, time.c</p><span class="toc-summary__sub">Key formulas</span><div class="toc-summary__math"><span class="arithmatex">\(\text{IRR} = \frac{E_{\text{treat}}/T_{\text{treat}}}{E_{\text{control}}/T_{\text{control}}}\)</span><span class="arithmatex">\(\log \text{IRR} = \log_e(\text{IRR}) \qquad SE_{\log \text{IRR}} = \sqrt{\frac{1}{E_{\text{treat}}}+\frac{1}{E_{\text{control}}}}\)</span></div>'
---
# Incidence Rate Ratios

> **Chapter 3 · Effect Sizes** · _AI-generated study companion to Harrer, Cuijpers, Furukawa & Ebert's *Doing Meta-Analysis with R* — not authoritative; trust the book._

<div class="ep-nav" markdown>

[← Risk Ratios & Odds Ratios](../chapter-3/risk-and-odds-ratios.md){ .md-button }

[Effect Size Correction: Bias, Unreliability, Range Restriction →](../chapter-3/effect-size-correction.md){ .md-button }

</div>

Risk and odds ratios count *how many* events happened in each arm — but they ignore *when* and *for how long*. Imagine two arms with the same number of deaths over 10 years, but in one arm the deaths cluster early and in the other they cluster late. The RR is ~1 ("no difference"), yet one group clearly survived longer. To capture that, you divide events not by headcount but by **person-time** — the total time participants were actually at risk — giving an **incidence rate**, and the ratio of two incidence rates is the **incidence rate ratio (IRR)**. This matters for supplement trials with **unequal or long follow-up**, where a plain RR quietly throws away the time dimension.

## The formula

First, **person-time**: sum every participant's time at risk (in days, weeks, or years). A person who has the event stops accruing time at that point; a person who finishes event-free accrues the full follow-up. The **incidence rate** is events over person-time:

$$\text{IR} = \frac{E}{T}$$

$E$ = number of events, $T$ = total person-time. The **IRR** divides one arm's rate by the other's:

$$\text{IRR} = \frac{E_{\text{treat}}/T_{\text{treat}}}{E_{\text{control}}/T_{\text{control}}}$$

Like RR and OR, the IRR is non-negative and centered at 1, so it too is **log-transformed** before pooling — and its standard error depends *only on the event counts*, not the person-time:

$$\log \text{IRR} = \log_e(\text{IRR}) \qquad SE_{\log \text{IRR}} = \sqrt{\frac{1}{E_{\text{treat}}}+\frac{1}{E_{\text{control}}}}$$

Prepare **`event.e`, `time.e`, `event.c`, `time.c`** — and the person-time units must be identical across every study (all person-years, or all person-weeks).

!!! note "Simplify"
    The trick is the denominator. RR/OR use *number of people*; IRR uses *person-time*, so a study where the treatment arm was simply watched **longer** doesn't get unfairly credited with "more events". Same events, more time at risk → lower rate. The log transform and the log-scale $SE$ then work exactly as they did for risk and odds ratios — pooling happens on $\log\text{IRR}$, and `metagen` back-transforms.

## Worked example

![Six participants tracked over ten years; four have the event at various points (ending their at-risk time) and two remain event-free to the end.](incidence-1.png){ .slide }
_Example of time-to-event data — Fig. 3.4, *Doing Meta-Analysis with R* (Harrer et al.)._
{ .slide-cap }

!!! example "Person-years, then an IRR"
    In the 6-participant study above, two people stay event-free for the full 10 years; the other four have the event at different points. Because assessments are yearly, the book takes the **midpoint** of the interval in which each event was found as its time at risk, giving times of $10, 1.5, 5.5, 4.5, 8.5, 10$. Summed: $T = 40$ person-years. With $E = 4$ events, $\text{IR} = 4/40 = 0.1$ — i.e. ~100 events per 1000 person-years.

    For a two-arm example: $E_{\text{treat}}=28$ over $T_{\text{treat}}=3025$, $E_{\text{control}}=28$ over $T_{\text{control}}=2380$. Same number of events, but the treatment arm accrued more time, so $\text{IRR} = (28/3025)/(28/2380) = 0.79$ — a *lower* rate in the treatment arm, which a plain RR (≈1 here) would have missed entirely.

## In R

```r
e_treat <- 28; e_contr <- 28       # events in each arm
t_treat <- 3025; t_contr <- 2380   # person-time in each arm (same units!)

irr <- (e_treat / t_treat) / (e_contr / t_contr)   # incidence rate ratio
log_irr <- log(irr)                                # log-transform for pooling
se_log_irr <- sqrt((1 / e_treat) + (1 / e_contr))  # SE from event counts only
c(irr = irr, log_irr = log_irr, se = se_log_irr)
```
```text
## irr 0.7867769   ...
```

The equal event counts (28 vs 28) would give RR ≈ 1; the IRR of 0.79 is the time correction showing up. In a full pool you pass the four columns to `metainc`, or `metagen` with pre-calculated `TE`/`seTE`.

!!! tip "▶ Verifying a meta-analysis"
    - **RR/OR used when follow-up differs between arms or studies.** If one supplement trial ran 6 months and another 3 years, or the two arms were observed for different durations, a headcount ratio ignores time — ask for an IRR (or a hazard ratio).
    - **IRR relied on when its assumptions break.** The IRR assumes the underlying risk is roughly **constant within each arm**. Bender & Beckmann found it adequate only when the arms' observation periods are similar **and** the baseline event risk is low (< 25%). High baseline risk or a risk that accelerates over time (e.g. mortality in advanced disease) → prefer a **hazard ratio**.
    - **Coarse assessment intervals.** Person-time is only a *best guess* when events are found at wide check-ins (the midpoint could be off by half a year here). Demand the sensitivity analysis the book prescribes: recompute the IRR three ways — using the interval **midpoint**, the last **event-free** visit, and the **detection** visit — and confirm the direction holds.
    - **Mismatched time units across studies.** All person-time must be in one unit before pooling; a study reporting person-*weeks* mixed with person-*years* silently corrupts the rate.

Next: cleaning up systematic distortions in these effect sizes — **effect-size corrections** for small-sample bias, unreliability, and range restriction.


<div class="ep-nav" markdown>

[← Risk Ratios & Odds Ratios](../chapter-3/risk-and-odds-ratios.md){ .md-button }

[Effect Size Correction: Bias, Unreliability, Range Restriction →](../chapter-3/effect-size-correction.md){ .md-button }

</div>
