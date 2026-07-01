# Chapter 7 — Test Yourself

Test your reading of the fixed-effects (plural) model, the between-groups Q-test, and the pitfalls that turn a subgroup split into an over-claim.

{{ multi_qcm(
    [
        "A review reports that a supplement is statistically significant in adults but not in teenagers, and concludes the effect differs by age group. What is the error?",
        [
            "It should have used a fixed-effect model within each subgroup",
            "Per-subgroup significance tests each effect against zero, not against the other subgroup; only Q-between tests the difference",
            "It forgot to log-transform the effect sizes",
            "Teenagers should always be the reference subgroup",
        ],
        [2],
        "Two subgroups can each be individually significant or not with no significant difference between them; only the between-groups Q-test licenses a moderation claim.",
    ],
    [
        "In the fixed-effects (plural) model, which single number decides whether the subgroups genuinely differ?",
        [
            "Each subgroup's own p-value against zero",
            "The largest subgroup's I-squared",
            "Q-between and its p-value, compared to a chi-squared with G minus 1 degrees of freedom",
            "The common tau-squared shared across subgroups",
        ],
        [3],
        "Q-between treats each subgroup's pooled effect as one observation and tests whether they scatter more than chance; it is the omnibus test of the difference.",
    ],
    [
        "Why is fixed-effects (plural) NOT the same as Chapter 4's fixed-effect model?",
        [
            "Here fixed means not random (fixed levels of a characteristic), whereas in Chapter 4 fixed effect meant one common true effect",
            "Here fixed refers to a fixed sample size across studies",
            "They are actually identical models with different names",
            "The plural version drops the random-effects pooling inside subgroups",
        ],
        [1],
        "Subgroups are usually fixed levels (e.g. employed/unemployed), giving several true effects — plural — but the levels are not a random draw; the word fixed does a different job than in Chapter 4.",
    ],
    [
        "A supplement maker runs a subgroup analysis across two dose levels, gets a non-significant Q-between, and advertises that the two doses work equally well. Why is this invalid?",
        [
            "A non-significant Q-between means the doses are proven identical",
            "Absence of evidence is not evidence of absence — a null Q-between, given low power, is the expected result even when a real difference exists",
            "Dose can never be a subgroup variable",
            "The doses should have been pooled fixed-effect first",
        ],
        [2],
        "Subgroup tests are underpowered, so a null Q-between fails to detect a difference rather than proving equivalence; declaring sameness from it is a misinterpretation, especially when a stakeholder wants equivalence.",
    ],
    [
        "A meta-analysis of RCTs splits studies into elderly versus adult by whether the reported MEAN age exceeds 65, and finds a higher effect in the elderly bucket. What flaw undermines the conclusion?",
        [
            "The subgroups should have been pooled with a common tau-squared",
            "Ecological bias — a study-average characteristic does not describe individuals, so the higher effect could come from younger people inside those studies",
            "Mean age is a continuous variable and needs meta-regression, which would fix the bias",
            "Sixty-five is too low a cutoff for elderly",
        ],
        [2],
        "Splitting on an aggregate study mean risks inferring an individual-level relationship from a study-level one; the book's rule is to never use aggregate data for subgroups unless the characteristic is uniform within each study.",
    ],
    shuffle=True,
) }}
