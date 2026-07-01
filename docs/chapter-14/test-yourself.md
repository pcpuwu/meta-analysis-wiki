# Chapter 14 — Test Yourself

Check your grasp of why meta-analysis is not automatically powered, how between-study heterogeneity taxes power, and why detecting a subgroup difference is so much harder than detecting an overall effect.

{{ multi_qcm(
    [
        "In a meta-analysis, what does statistical power represent?",
        [
            "The probability of rejecting the null hypothesis when a real effect exists",
            "The probability of a false positive at the 0.05 threshold",
            "The proportion of studies that reached significance individually",
            "The between-study variance of the pooled estimate",
        ],
        [1],
        "Power is the complement of the Type II error rate, the chance of detecting an effect given that the effect is genuinely real.",
    ],
    [
        "How does between-study heterogeneity affect the power of a random-effects meta-analysis?",
        [
            "It has no effect once at least six studies are pooled",
            "It adds the tau-squared term to the pooled standard error, shrinking the z-score and lowering power",
            "It raises power because disagreement between studies widens the effect",
            "It only matters for subgroup analyses, not for the overall pooled effect",
        ],
        [2],
        "The between-study variance tau-squared enters straight into the pooled standard error, inflating it, which shrinks the z-score and directly lowers power.",
    ],
    [
        "A supplement meta-analysis pools five small trials, finds a non-significant pooled effect, and concludes the supplement does not work. What should a reviewer note first?",
        [
            "The conclusion is sound because pooling always confers enough power",
            "A non-significant pool may just be underpowered, so a power analysis against the smallest clinically meaningful effect is needed before accepting a null",
            "The trials should have been analysed individually rather than pooled",
            "A larger alpha should have been used to reach significance",
        ],
        [2],
        "A non-significant pooled effect can mean the treatment does nothing or that there was never enough power to tell; run a power analysis at the outcome MCID before accepting no effect.",
    ],
    [
        "A review reports an effect that is significant in the high-dose subgroup but not the low-dose subgroup, and claims this proves dose matters. Why is this claim suspect?",
        [
            "Comparing one significant and one non-significant result is not a test of whether the two subgroups differ, and the formal difference test is usually underpowered",
            "Subgroup effects can never be trusted regardless of the test used",
            "High-dose subgroups always have larger standard errors than low-dose ones",
            "The subgroups should have been pooled into a single overall estimate instead",
        ],
        [1],
        "A difference test compares the two pooled effects directly, and its standard error combines both subgroups' uncertainty, so a significant-versus-not comparison is not a difference test and typically lacks the power to support the claim.",
    ],
    shuffle=True,
) }}
