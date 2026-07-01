# Chapter 12 — Test Yourself

Network meta-analysis: direct versus indirect evidence, transitivity and consistency, netmeta with P-scores, and Bayesian NMA with SUCRA and MCMC convergence.

{{ multi_qcm(
    [
        "Two migraine drugs A and C were never tested against each other, but both were tested against placebo B. How does NMA compare A and C?",
        [
            "It cannot, because no head-to-head trial exists",
            "It builds indirect evidence by subtracting the two direct edges through the shared comparator B",
            "It averages the raw effect sizes of A and C ignoring B",
            "It requires a new trial before ranking",
        ],
        [2],
        "NMA borrows the shared comparator: the A-vs-C indirect effect is the difference of the two direct edges routed through B, letting treatments be compared without a direct trial.",
    ],
    [
        "Why is indirect evidence always less precise than direct evidence?",
        [
            "Because it uses a smaller sample size by definition",
            "Because the variance of the indirect estimate is the SUM of the two direct variances",
            "Because it ignores heterogeneity",
            "Because Bayesian priors widen it",
        ],
        [2],
        "Adding variances across the two direct edges means an inferred comparison always carries more uncertainty than an observed one.",
    ],
    [
        "The A-vs-placebo trials enrolled young, mild cases while the C-vs-placebo trials enrolled old, severe cases. Which NMA assumption is threatened, and can it be tested statistically?",
        [
            "Consistency, and it is tested with a funnel plot",
            "Transitivity, which is threatened by unevenly distributed effect-modifiers and cannot be tested statistically, only defended by design",
            "Convergence, tested with a trace plot",
            "Transitivity, which is confirmed by a significant Egger's test",
        ],
        [2],
        "Uneven effect-modifiers make placebo a different anchor across edges, breaking transitivity; it is argued from populations and designs, while its statistical shadow (consistency) is what diagnostics check.",
    ],
    [
        "A netmeta output reports a network I-squared of 89.6% but was fitted with fixed = TRUE. What is the correct audit response?",
        [
            "Accept it, since fixed-effect models handle high I-squared best",
            "A high network I-squared under a fixed-effect model is a contradiction; demand the random-effects re-fit",
            "The I-squared should be ignored in network models",
            "Switch to a Bayesian model to avoid the issue",
        ],
        [2],
        "An I-squared near 90% signals substantial inconsistency and heterogeneity; the fixed-effect assumption is wrong and the analysis should be re-fitted with random = TRUE.",
    ],
    [
        "A supplement NMA reports individual therapy with a P-score of 0.996 and declares it the proven best treatment. What must a reviewer check first?",
        [
            "Whether the P-score exceeds 0.999",
            "Whether the top treatments' confidence intervals overlap on the forest plot, since P-scores and SUCRA hide uncertainty",
            "Whether the network used a Bayesian prior",
            "Whether the effect metric was an odds ratio",
        ],
        [2],
        "A high P-score or SUCRA is not proof of being best; overlapping intervals among the top treatments mean no single winner can be declared.",
    ],
    [
        "A Bayesian NMA reports SUCRA scores but shows no trace plot, no Gelman-Rubin PSRF, and no burn-in settings. Why is this unverifiable?",
        [
            "SUCRA can only be computed in the frequentist framework",
            "Without convergence evidence the MCMC estimates could be noise; the PSRF should be below 1.05 and burn-in and iteration counts should be reported",
            "Bayesian models never need convergence checks",
            "SUCRA requires a comparison-adjusted funnel plot to be valid",
        ],
        [2],
        "MCMC results are trustworthy only if the chains converged; missing trace plots, PSRF, and adequate iterations mean the posterior may be unreliable.",
    ],
    shuffle=True,
) }}
