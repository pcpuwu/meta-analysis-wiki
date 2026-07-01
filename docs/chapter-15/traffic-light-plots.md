---
summary: '<p>The summary bar plot (previous lesson) answers &quot;how biased is the evidence base, domain by domain?&quot; — but it aggregates.</p><span class="toc-summary__sub">Key ideas</span><p class="toc-summary__chips">traffic-light plot · columns · Overall · both a colour and a symbol · every · Down a column</p>'
---
# Traffic-Light Plots

> **Chapter 15 · Risk of Bias Plots** · _AI-generated study companion to Harrer, Cuijpers, Furukawa & Ebert's *Doing Meta-Analysis with R* — not authoritative; trust the book._

<div class="ep-nav" markdown>

[← Risk-of-Bias Data & Summary Plots](../chapter-15/rob-summary-plots.md){ .md-button }

[From Means, Regression Coefficients, Correlations, ANOVA & t-Tests →](../chapter-17/from-means-and-tests.md){ .md-button }

</div>

The summary bar plot (previous lesson) answers "how biased is the evidence base, domain by domain?" — but it aggregates. It won't tell you *which* study is the red one, and when a reviewer wants to challenge a pooled effect, that's exactly the question that matters: is the study driving the result also the study that failed blinding? The **traffic-light plot** answers it. It lays every study's per-domain judgment out as a grid of coloured dots — one row per study, one column per domain — so you can trace a single trial across all its bias domains and see its overall verdict. `{robvis}` builds it with `rob_traffic_light`, the companion to `rob_summary`, from the *same* input table.

## Building it

Nothing new is needed — feed the same risk-of-bias table (the `Study` / `D1`…`Dn` / `Overall` / `Weight` format from the last lesson) and name the tool:

```r
library(robvis)
rob_traffic_light(data = data_rob2, tool = "ROB2")   # RoB-2 example data
```

The book notes a harmless `ggplot2` warning here ("All aesthetics have length 1, but the data has 54 rows...") — it's about how the dots are drawn, not a problem with your data; ignore it.

![RoB-2 traffic-light plot: 9 studies (rows) × 5 domains + Overall (columns), each cell a coloured dot — green + Low, yellow − Some concerns, red ✕ High.](unnamed-chunk-483-1.png){ .slide }
_RoB-2 traffic-light plot (`data_rob2`) — Ch. 15, *Doing Meta-Analysis with R* (Harrer et al.)._
{ .slide-cap }

## Reading it

The grid is dense but every cell is self-explanatory once you know the key:

- **Rows** are studies (`Study 1`…`Study 9`); **columns** are the RoB-2 domains D1–D5, with a shaded **Overall** column on the right.
- Each dot carries **both a colour and a symbol** so it survives greyscale printing and colour-blindness: green **+** = *Low*, yellow **−** = *Some concerns*, red **✕** = *High*. The domain legend at the foot spells out what D1–D5 mean (D1 randomisation, D2 deviations from intended intervention, D3 missing data, D4 outcome measurement, D5 selection of the reported result).
- The **Overall** column follows the RoB-2 aggregation rule you'll want to verify: a study is only *Low* overall if it's low on **every** domain, and it goes *High* overall if any domain is high. Scan Study 4 — a single red D3 drags its Overall to red, even though four of its five domains are green. That "one bad domain sinks the study" logic is the whole point of a domain-based tool, and the plot makes it legible.

Read it two ways. **Down a column** tells you which *domain* is systematically weak (the same story the summary bar plot tells, but now you can name the offending studies). **Across a row** tells you how fragile a *single study* is — useful the moment that study turns out to carry a large meta-analysis weight. The ROBINS-I template renders the same layout for non-randomised studies, with seven domains and the four-level scale (adding a dark-red **!** = *Critical*):

![ROBINS-I traffic-light plot: 12 studies × 7 domains, four judgment levels including a dark-red Critical symbol.](unnamed-chunk-484-1.png){ .slide }
_ROBINS-I traffic-light plot (`data_robins`) — 7 domains, judgments Low / Moderate / Serious / Critical._
{ .slide-cap }

## When to use it, and tuning it

Use the **summary bar plot** for the headline ("the evidence is weak on outcome measurement") and the **traffic-light plot** when you need per-study accountability — for a sensitivity analysis, or to justify excluding / down-weighting a specific trial. They're complements, not substitutes; a thorough review shows both.

The one practical knob is `psize` (default `20`), the dot size. With many studies the grid grows too tall to be readable, so shrink the dots:

```r
# 18-study example, dots shrunk from 20 to 8 so the grid stays compact
rob_traffic_light(data = new_rob2_data, tool = "ROB2", psize = 8)
```

As with `rob_summary`, `colour = "colourblind"` (or your own low→high-ordered hex vector) restyles the palette. Both functions return a `ggplot` object, so you can post-process — `+ ggtitle("…")` — and save with `ggsave(plot = ..., filename = "rob.png", dpi = 1000)` at publication resolution; unlike the bar plot there are no recommended `width`/`height` values, since the right size depends on how many studies and domains you're showing.

!!! tip "▶ Verifying a meta-analysis"
    - **The red row that carries the pool.** Cross-reference the traffic-light rows against the forest plot's weights: if a study with a red **Overall** holds a large share of the weight, the pooled effect is leaning on biased evidence — ask for the leave-one-out result with that study removed.
    - **A whole red column.** If one domain (say D4, outcome measurement — endemic in unblinded supplement trials with self-reported endpoints) is red across most studies, no amount of pooling fixes it; that domain caps the certainty and should trigger a GRADE downgrade, not a footnote.
    - **Overall greener than its domains.** The Overall dot should follow RoB-2's algorithm — *Low* only if all domains are low, *High* if any is high. A study shown *Low overall* while sporting a red domain means the aggregation rule was overridden or hand-fudged; question it.
    - **Traffic-light plot missing entirely.** A review that shows only the summary bar plot has hidden *which* studies are weak — precisely the information needed to audit sensitivity analyses. Request the per-study grid.
    - **Tool / version / template unnamed.** RoB-2 has three levels, ROBINS-I four; a grid whose legend doesn't state the tool (and template) can't be checked against the design of the included studies — insist it be labelled.

Next chapter: pulling these strands together with **GRADE**, where the risk-of-bias judgments you've just learned to read become one of the formal domains that raise or lower the certainty of the pooled evidence.


<div class="ep-nav" markdown>

[← Risk-of-Bias Data & Summary Plots](../chapter-15/rob-summary-plots.md){ .md-button }

[From Means, Regression Coefficients, Correlations, ANOVA & t-Tests →](../chapter-17/from-means-and-tests.md){ .md-button }

</div>
