# Chapter 17 — Test Yourself

Check your grasp of converting means, t, F, correlations, p-values and chi-square into a common effect-size scale, plus number needed to treat and multi-arm pooling.

{{ multi_qcm(
    [
        "A study reports a group mean with its standard error and the group sample size. What must you do before forming a standardized mean difference?",
        [
            "Recover the standard deviation via SD equals SE times the square root of n",
            "Divide the mean by the standard error to get the effect directly",
            "Treat the standard error as the standard deviation and proceed",
            "Convert the mean into a point-biserial correlation first",
        ],
        [1],
        "A mean's standard error is its standard deviation with the sample size factored out, so SD equals SE times the square root of n recovers the SD before an SMD can be formed.",
    ],
    [
        "An older trial reports its supplement effect only as a one-way ANOVA F statistic with two arms. What must a reviewer additionally check after converting F to an SMD?",
        [
            "That the direction or sign of the effect was restored from the reported means, since F is unsigned",
            "That the F value was doubled before conversion",
            "That the two arms were treated as a single pooled group",
            "That Hedges g was never applied to the result",
        ],
        [1],
        "The square-root conversion from F loses the sign, so the direction of the effect must be restored from the reported means, otherwise supplement-better and placebo-better are indistinguishable.",
    ],
    [
        "A study gives only Cohen's d equal to 0.71 and a p-value, with no CI or SDs. A reviewer sees the standard error was back-computed from a reported threshold of p less than 0.05. What is the concern?",
        [
            "An inequality should never yield a point standard error, so the derived precision and weight are unreliable",
            "The effect size should have been reported as Hedges g instead",
            "The conversion needs the number of domains, not the sample size",
            "P-values above 0.01 cannot be converted at all",
        ],
        [1],
        "Back-computing a standard error needs an actual p-value and the sample size; a threshold like p less than 0.05 is a lossy inequality that should never produce a precise-looking point standard error.",
    ],
    [
        "One included study contributed an odds ratio recovered from a p-value and passed to metagen as a raw ratio with a raw-scale standard error. What is wrong?",
        [
            "Odds and risk ratios must be pooled on the log scale, so the log effect and log standard error should have been used",
            "Odds ratios cannot be derived from p-values under any circumstances",
            "The study should have used a chi-square conversion instead",
            "The raw ratio needed to be squared before pooling",
        ],
        [1],
        "Ratio effect sizes are pooled on the log scale, so a p-derived odds ratio must enter metagen as its log effect and log standard error, not as a raw ratio.",
    ],
    [
        "A supplement trial has two active dose arms and one shared placebo arm, and the analyst entered each dose-versus-placebo comparison as a separate study. What is the error and the fix?",
        [
            "It double-counts the shared placebo group and fakes precision; the active arms should be combined with pool.groups so the placebo is counted once",
            "It is correct because more comparisons always improve power",
            "The placebo arm should be dropped entirely from the analysis",
            "The two dose arms should be meta-analysed as separate NNTs",
        ],
        [1],
        "Entering each active-versus-placebo comparison separately counts the shared control multiple times, inflating its contribution; pooling the active arms first with pool.groups keeps the placebo counted once.",
    ],
    shuffle=True,
) }}
