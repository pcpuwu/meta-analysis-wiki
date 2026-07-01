# Chapter 3 — Test Yourself

Check your grip on effect sizes: what an effect size is, the mean-difference and ratio metrics, person-time, the single-group transforms, and the data problems an auditor must catch before pooling.

{{ multi_qcm(
    [
        "According to the chapter, every effect size that enters a pool must carry two numbers. Which pair?",
        [
            "The p-value and the sample size",
            "The magnitude-and-direction estimate and its standard error",
            "The raw mean and the raw standard deviation",
            "The confidence interval width and the degrees of freedom",
        ],
        [2],
        "An effect size states the direction and magnitude of a relationship, and it must come with a standard error, because without an SE it cannot be weighted or pooled at all.",
    ],
    [
        "Why are risk ratios and odds ratios log-transformed before they are pooled?",
        [
            "Because logging removes the need for a control arm",
            "Because the log converts a ratio into an absolute risk difference",
            "Because the ratio scale is asymmetric around 1 and non-normal, and taking the natural log straightens it so no-effect maps to 0",
            "Because logging makes small studies count more than large ones",
        ],
        [3],
        "On the raw ratio scale a halving is 0.5 while a doubling is 2, so equal effects are not equidistant from 1; the natural log makes the scale symmetric and the sampling distribution roughly normal.",
    ],
    [
        "A supplement review pools several depression-questionnaire pilot trials, most with fewer than 20 participants per arm, using uncorrected Cohen d as the standardized mean difference. What should a reviewer say?",
        [
            "This is fine, since standardization already removes small-sample bias",
            "The effects are inflated by small-sample bias, so ask for Hedges g instead of raw d",
            "The trials should be pooled as raw mean differences, not standardized",
            "The sign of every effect must be flipped before pooling",
        ],
        [2],
        "An uncorrected SMD runs upward in small samples, badly when n is 20 or less; Hedges g applies the small-sample correction and is the routine, expected choice in biomedicine.",
    ],
    [
        "A trial with treatment A, treatment B, and one shared control C is entered into the forest plot as two independent rows, both reusing control C. What is the problem, and what is Cochrane recommended default fix?",
        [
            "No problem; two comparisons from one trial are always independent",
            "Control C is double-counted, inflating the trial weight; combine arms A and B into one comparison against C",
            "The trial should simply be excluded because it has three arms",
            "Log-transform both comparisons to remove the correlation",
        ],
        [2],
        "Reusing the shared control makes the two effects correlated and falsely precise, inflating weight; combining the treatment arms into a single comparison removes the double-counting, though it can hide which treatment worked.",
    ],
    [
        "A pool of rare-adverse-event rates reports proportions near zero with strikingly tight confidence intervals, and the analysis averaged the raw proportions directly. What went wrong?",
        [
            "Nothing; proportions near zero always have tight intervals",
            "The proportions needed a Fisher z transform, which was skipped",
            "The proportions should have been logit-transformed before pooling, so the raw-scale pool understates their uncertainty",
            "The events should have been pooled as an incidence rate ratio using person-time",
        ],
        [3],
        "A proportion is bounded in the zero-to-one range, so near the edges its standard-error formula artificially compresses; the logit transform pulls it toward normality so the pooled uncertainty is honest.",
    ],
    shuffle=True,
) }}
