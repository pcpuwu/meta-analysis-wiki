# Chapter 5 — Test Yourself

Check your grip on heterogeneity: Cochran Q against its chance budget, the I-squared and H-squared rescalings, tau-squared and tau in the effect metric, prediction intervals, and the outlier, influence and GOSH tools for locating what drives the scatter.

{{ multi_qcm(
    [
        "What does the I-squared statistic actually report?",
        [
            "The absolute spread of true effects in the effect-size units",
            "The proportion of the observed variation that is real between-study heterogeneity rather than sampling error",
            "The probability that the pooled effect is statistically significant",
            "The number of studies needed to reach significance",
        ],
        [2],
        "I-squared rescales Q into the share of total scatter that exceeds the chance budget K minus 1; it is a proportion, and says nothing about how large the true-effect spread is in real units.",
    ],
    [
        "A review pools 6 heterogeneous supplement trials with a fixed-effect model and reports I-squared equal to 70 percent. What should a reviewer say?",
        [
            "The high I-squared is fine because a fixed-effect model already accounts for heterogeneity",
            "An I-squared of 70 percent means the true effects certainly span a huge clinical range",
            "The substantial heterogeneity undercuts the fixed-effect assumption of one common effect, so ask for the random-effects result plus tau and a prediction interval",
            "The Q-test should decide the model, so nothing more is needed",
        ],
        [3],
        "A substantial I-squared contradicts the single-common-effect premise of fixed-effect pooling; the reviewer should request random-effects and the magnitude measures, since I-squared alone is a proportion, not an amount.",
    ],
    [
        "A review of 5 studies reports a non-significant Q-test and concludes the studies are homogeneous. Why is that inference unsafe?",
        [
            "The Q-test is over-powered with few studies, so it always rejects homogeneity",
            "The Q-test is under-powered with few studies, so a non-significant Q is evidence of nothing, not evidence of homogeneity",
            "Q cannot be computed for fewer than 10 studies",
            "A non-significant Q always means tau-squared is exactly zero",
        ],
        [2],
        "With only a handful of studies the Q-test rarely reaches significance even when real heterogeneity exists; a non-significant Q from small k should be met by asking for I-squared with its CI and the prediction interval.",
    ],
    [
        "A pooled supplement effect is significant and positive, but the prediction interval crosses zero, while the abstract calls the supplement effective. What is the correct reviewer judgement?",
        [
            "The prediction interval crossing zero proves the supplement does not work on average",
            "The prediction interval is irrelevant once the confidence interval is positive",
            "The claim must be qualified, because a zero-crossing prediction interval means a future study in some context could find no effect or harm, so benefit is not guaranteed everywhere",
            "The confidence interval and prediction interval always agree, so there is no issue",
        ],
        [3],
        "The confidence interval speaks to the average effect while the prediction interval carries the study-to-study risk; a zero-crossing PI means an unconditional effective claim should become effective on average but not guaranteed in every context.",
    ],
    [
        "The book gives an a-priori rule of thumb for when to run outlier and influence checks. What triggers them, and what distinguishes an outlier from an influential case?",
        [
            "Run them when I-squared exceeds 50 percent; an outlier has an extreme effect size, while an influential case substantially changes the result when removed",
            "Run them only when the Q-test is significant; the two terms mean the same thing",
            "Run them whenever k exceeds 50; an influential case is always the study with the smallest effect",
            "Run them only after publication-bias tests; an outlier is any study with a wide confidence interval",
        ],
        [1],
        "The book advises investigating once I-squared passes 50 percent; an outlier has an extreme effect defined by non-overlapping CIs, whereas an influential case, often a high-weight study, moves the pooled result when dropped.",
    ],
    shuffle=True,
) }}
