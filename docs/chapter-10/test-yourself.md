# Chapter 10 — Test Yourself

Three-level meta-analysis: dependent effect sizes, the nested rma.mv formula, reading two variance components, and subgroup moderators that keep the nesting intact.

{{ multi_qcm(
    [
        "Why is every conventional random-effects meta-analysis already a two-level model?",
        [
            "Because it always uses two different effect-size metrics",
            "Because it has two error terms: sampling error at the participant level and between-study heterogeneity at the study level",
            "Because it requires at least two moderators",
            "Because it pools both fixed and random effects",
        ],
        [2],
        "The random-effects equation splits into a participant level (sampling error) nested within a study level (between-study heterogeneity), so the two-level nesting was always present.",
    ],
    [
        "A supplement trial reports five effect sizes from the same participants across different outcomes, and all five are pooled as independent studies. What error is this?",
        [
            "The unit-of-analysis error, which shrinks apparent heterogeneity and inflates false positives",
            "A publication-bias error",
            "A transitivity violation",
            "An error that widens the confidence interval too much",
        ],
        [1],
        "Treating dependent effects as independent fakes precision: the pooled SE comes out too small and the CI too narrow, so a null result can look significant.",
    ],
    [
        "In rma.mv you see random = ~ 1 | es.id/author. Why should an auditor flag this?",
        [
            "The tilde-1 should be tilde-0 for a random intercept",
            "The slash order is reversed: the cluster (study, author) must be on the LEFT and the effect on the right, so this models the wrong nesting",
            "rma.mv does not accept a slash at all",
            "You can never nest effects within authors",
        ],
        [2],
        "The grammar is cluster/effect_within_cluster; the study should be left of the slash. Reversing it silently models a different structure, the most common misspecification.",
    ],
    [
        "A three-level result reports only one heterogeneity number and no I-squared split across levels. What should you ask for?",
        [
            "A larger sample of participants",
            "Both variance components, tau-squared Level 2 and tau-squared Level 3, or the multilevel I-squared split, since a three-level model estimates two heterogeneity variances",
            "A fixed-effect re-fit",
            "The Egger's test result",
        ],
        [2],
        "A correctly specified three-level model splits the heterogeneity bucket in two; reporting a single number leaves the level structure unclear and hides where the variance lives.",
    ],
    [
        "A three-level subgroup model gives intercept 0.58 for the reference (high) group and a coefficient of -0.19 for the low group. The authors report the low group's effect as -0.19. What is wrong?",
        [
            "Nothing, the coefficient is the group effect",
            "Coefficients are differences from the reference, so the low group's effect is 0.58 + (-0.19) = 0.39, not -0.19",
            "They should have used the slope instead of the intercept",
            "The reference group should always be the low group",
        ],
        [2],
        "In the meta-regression framing you cannot read a subgroup mean straight off the estimate column; you must add the coefficient to the intercept, and judge overall difference by the omnibus Test of Moderators first.",
    ],
    shuffle=True,
) }}
