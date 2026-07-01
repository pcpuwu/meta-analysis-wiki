# Chapter 6 — Test Yourself

Check your grip on forest-plot anatomy, meta::forest arguments, and drapery plots — and on spotting a figure that flatters its result.

{{ multi_qcm(
    [
        "On a forest plot, what does the AREA of each study's square encode?",
        [
            "The study's point estimate on the x-axis",
            "The study's inverse-variance weight in the pool",
            "The width of the study's confidence interval",
            "Whether the study crossed the reference line",
        ],
        [2],
        "The square's size is the study's weight — bigger square means more influence on the pooled effect. Position, not size, carries the point estimate.",
    ],
    [
        "A supplement meta-analysis reports a risk ratio and plots it on a plain linear x-axis with the reference line drawn at 0. What is wrong?",
        [
            "Nothing — a reference line at 0 is correct for any measure",
            "Ratios need a logarithmic axis and a reference line at 1, not 0",
            "The reference line should be at the pooled estimate, not a fixed value",
            "Risk ratios cannot be shown on a forest plot at all",
        ],
        [2],
        "For a ratio measure no effect is 1 (not 0) and the axis should be logarithmic so halving and doubling are mirror images; a linear axis with a reference line at 0 means the figure is mislabelled.",
    ],
    [
        "A reviewer sees a narrow pooled diamond that looks decisive, but the individual study squares are scattered widely along the x-axis. What should the reviewer look for before trusting the summary?",
        [
            "A larger sample size in the biggest study",
            "A printed heterogeneity measure such as I-squared or tau-squared, and ideally a prediction interval",
            "Confirmation that the studies were alphabetised",
            "A JAMA rather than a RevMan5 layout",
        ],
        [2],
        "Wide scatter with a narrow diamond hides heterogeneity; the prediction interval (and I-squared or tau-squared) shows how wide a future study's true effect could be — for the ThirdWave data the diamond looked tight but the prediction interval crossed zero.",
    ],
    [
        "Which meta::forest argument, if hand-picked by an author, could push a far-out study off-screen or squeeze the axis so wide intervals look tight?",
        [
            "sortvar",
            "smlab",
            "xlim",
            "col.diamond",
        ],
        [3],
        "xlim sets the x-axis limits; a hand-set value can clip an outlier or compress the scale so imprecise studies look consistent. Ask for the default or symmetric axis.",
    ],
    [
        "How does a drapery plot improve on a forest plot, and what does it give up in exchange?",
        [
            "It shows the whole p-value curve at any threshold, but omits the per-study effect/CI/weight table needed to reproduce the pooling",
            "It proves causation, but only works for ratio measures",
            "It removes heterogeneity, but requires more than 100 studies",
            "It replaces the forest plot entirely with no downside",
        ],
        [1],
        "A drapery plot draws each study's full p-value function so you read intervals at any confidence level, not just 0.05 — but it drops the numeric table, so the authors recommend using it in addition to, not instead of, a forest plot.",
    ],
    shuffle=True,
) }}
