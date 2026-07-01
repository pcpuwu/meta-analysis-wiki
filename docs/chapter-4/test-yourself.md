# Chapter 4 — Test Yourself

Check your grip on pooling: the fixed-effect and random-effects models, inverse-variance and Mantel-Haenszel weighting, the tau-squared estimators, the Knapp-Hartung adjustment, and which meta function fits which data.

{{ multi_qcm(
    [
        "The random-effects model weights each study by 1 over (s-squared plus tau-squared) instead of 1 over s-squared. What is the practical consequence of adding tau-squared to every denominator?",
        [
            "It gives even more weight to the single largest study",
            "It pulls the weights closer together, so small studies get relatively more weight than under the fixed-effect model",
            "It removes sampling error entirely from the estimate",
            "It forces the pooled effect to equal the simple unweighted average",
        ],
        [2],
        "Adding the between-study variance to every study variance stops a huge study from dominating, so random-effects gives relatively more weight to small studies than fixed-effect does.",
    ],
    [
        "You are auditing a random-effects meta-analysis and the pooled row reports a t-statistic rather than a z. What does that tell you?",
        [
            "The Knapp-Hartung adjustment for the confidence interval is switched on",
            "A fixed-effect model was used",
            "The tau-squared estimator was DerSimonian-Laird",
            "The outcome was binary rather than continuous",
        ],
        [1],
        "Knapp-Hartung builds the confidence interval from a t-distribution instead of a normal, widening it to reflect uncertainty in tau-squared; a t in the pooled row is the tell-tale that it is on.",
    ],
    [
        "A review pools a set of rare-adverse-event trials as odds ratios by log-transforming each study ratio and applying generic inverse-variance weights. What should a reviewer challenge?",
        [
            "Nothing; inverse-variance is always the safest choice for binary data",
            "That odds ratios can never be pooled, only risk ratios",
            "That with sparse data the log-ratio standard error is unreliable, so Mantel-Haenszel weighting from the raw 2x2 counts is the robust default",
            "That the Knapp-Hartung adjustment cannot be used on binary outcomes",
        ],
        [3],
        "With few events the computed standard error is a poor estimate of precision; Mantel-Haenszel weights are built from the counts themselves and stay well-behaved, which is why metabin defaults to them.",
    ],
    [
        "A supplement review pools a mixed bag of real-world trials with a fixed-effect model and reports a tight confidence interval. What is the correct reviewer move?",
        [
            "Accept it, since the fixed-effect model is the default in most fields",
            "Challenge the model choice and ask for the random-effects result, since fixed-effect assumes one common true effect and understates uncertainty across heterogeneous studies",
            "Ask for the raw mean differences instead of standardized ones",
            "Require that all studies be re-pooled with Mantel-Haenszel weights",
        ],
        [2],
        "Fixed-effect is only defensible when heterogeneity is genuinely absent and one common effect is plausible; for a heterogeneous real-world corpus a reviewer should compare against the random-effects version.",
    ],
    [
        "Which tau-squared estimator does the book recommend as a rule of thumb, and what is the known weakness to flag?",
        [
            "REML for continuous outcomes and Paule-Mandel for binary, while DerSimonian-Laird is biased when studies are few and heterogeneity is high",
            "DerSimonian-Laird for everything, since it is the modern default",
            "Sidik-Jonkman for all outcomes regardless of the amount of heterogeneity",
            "Empirical Bayes for binary outcomes and Cohen for continuous ones",
        ],
        [1],
        "The book advises REML for continuous and Paule-Mandel for binary outcomes; plain DerSimonian-Laird is biased in the common situation of few studies with high heterogeneity, which is a flag to raise.",
    ],
    shuffle=True,
) }}
