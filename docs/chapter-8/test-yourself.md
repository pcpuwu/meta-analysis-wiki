# Chapter 8 — Test Yourself

Check your handle on the mixed-effects meta-regression model, the R-squared analog, and the overfitting/permutation-test guardrails an auditor relies on.

{{ multi_qcm(
    [
        "What makes meta-regression a mixed-effects model?",
        [
            "It mixes odds ratios and mean differences in one fit",
            "It combines a fixed part (intercept plus slope times covariate) with a random part (between-study error scattered around the line)",
            "It randomly assigns studies to predictors",
            "It mixes fixed-effect and random-effects pooling within each subgroup",
        ],
        [2],
        "The systematic fixed part theta plus beta times x is combined with the random between-study term zeta, so predicted effects tilt with the covariate while studies still scatter around the line.",
    ],
    [
        "In the R-squared analog R-squared-star, what does a large value mean?",
        [
            "The raw data points lie exactly on the fitted line",
            "The predictor explains a large fraction of the true-effect heterogeneity — residual tau-squared collapsed relative to the original tau-squared",
            "The slope is guaranteed to be causal",
            "Sampling error was eliminated from every study",
        ],
        [2],
        "R-squared-star is one minus residual tau-squared over total tau-squared — the percent reduction in between-study heterogeneity from the random-effects to the mixed-effects model, measured on true effects.",
    ],
    [
        "A supplement review fits a dose-response slope on 6 RCTs, reports R-squared-star of 80 percent, and calls dose a confirmed driver of effect. What is the reviewer's main concern?",
        [
            "R-squared-star cannot exceed 50 percent, so the number is impossible",
            "With far fewer than about 10 studies per covariate, a large R-squared-star is likely overfitting — explaining noise, not signal",
            "Dose must be log-transformed before regression",
            "The intercept should have been reported as the finding instead",
        ],
        [2],
        "Meta-regression is shaky below roughly 10 studies per predictor; with only 6 studies a big R-squared-star should raise overfitting suspicion rather than confidence, so treat the slope as suggestive.",
    ],
    [
        "A multiple meta-regression on 30 supplement RCTs adds four predictors, and one turns significant. Which check does the book insist on before the finding can be reported?",
        [
            "Re-running it with a fixed-effect model",
            "A permutation test that shuffles effect sizes against predictors and counts how often the shuffled statistic beats the real one",
            "Dropping the intercept from the model",
            "Switching from Hedges g to an odds ratio",
        ],
        [2],
        "With few studies and many predictors the p-value is fragile; the book says always run permutest before reporting a meta-regression, since a real predictor should not survive shuffling.",
    ],
    [
        "In a multiple meta-regression, why prefer a lower AICc over a higher R-squared-star when judging whether adding a predictor helped?",
        [
            "AICc measures causation while R-squared-star measures correlation",
            "AICc rewards fit but penalises extra predictors, acting as a built-in overfitting brake, whereas R-squared-star only ever rises as predictors are added",
            "R-squared-star cannot be computed for more than one predictor",
            "AICc is required by the metafor package but R-squared-star is not",
        ],
        [2],
        "R-squared-star climbs with any added predictor, so a bigger model always looks better by it; AICc docks the model for extra terms, so a lower AICc confirms genuine improvement rather than added flexibility.",
    ],
    shuffle=True,
) }}
