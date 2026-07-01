# Chapter 9 — Test Yourself

Publication bias and the toolkit that hints at it: funnel plots, Egger and Peters tests, trim-and-fill, PET-PEESE, p-curve, selection models, and the honest conclusion that no single method wins.

{{ multi_qcm(
    [
        "What is the formal definition of publication bias used in the chapter?",
        [
            "The probability that a study gets published depends on its results",
            "A pooling model that fits the data poorly",
            "Studies that use the wrong effect-size metric",
            "Any meta-analysis with high heterogeneity",
        ],
        [1],
        "Publication bias exists when publication depends on results; the missing studies are disproportionately the null and negative ones, so the pooled effect is biased upward.",
    ],
    [
        "A supplement review of 6 trials runs Egger's test, gets p = 0.30, and concludes there is no publication bias. What is the flaw?",
        [
            "Egger's test should never be used on supplement data",
            "With fewer than 10 studies the test is badly underpowered, so a non-significant result is meaningless, not reassuring",
            "A p of 0.30 actually confirms strong bias",
            "They should have used a fixed-effect funnel instead",
        ],
        [2],
        "The standard rule is to run asymmetry tests only when K is at least 10; below that the test has no power, so a null result proves nothing.",
    ],
    [
        "A review reports a Hedges g outcome and runs plain Egger's regression, finding significant asymmetry. Why should an auditor be cautious?",
        [
            "Egger's test cannot be run on standardized mean differences at all",
            "An SMD's standard error formula contains the SMD itself, so effect and SE are artefactually correlated and can manufacture asymmetry",
            "Hedges g always produces symmetric funnels",
            "Significant asymmetry always means the data were fabricated",
        ],
        [2],
        "For SMD outcomes the Pustejovsky-Rodgers corrected SE should be used, otherwise the asymmetry may be an artefact rather than real small-study effects.",
    ],
    [
        "A meta-analysis with I-squared around 63% reports a trim-and-fill corrected effect as its headline result. What is the correct audit response?",
        [
            "Trim-and-fill is the gold standard, so accept it",
            "Trim-and-fill is unreliable under high heterogeneity and its output is a what-if sensitivity figure, not the true effect",
            "The corrected number should be treated as more precise than the original",
            "High heterogeneity makes trim-and-fill more accurate",
        ],
        [2],
        "Under substantial heterogeneity legitimate large studies get trimmed and mirrored, invalidating the correction; the corrected estimate is only a sensitivity analysis.",
    ],
    [
        "P-curve differs fundamentally from funnel-based methods because it asks which question?",
        [
            "Whether small studies show larger effects than large ones",
            "Whether the significant p-values are right-skewed and therefore carry evidential value, ignoring effect sizes entirely",
            "How many studies are missing from the left side of the funnel",
            "What the pooled effect would be with zero standard error",
        ],
        [2],
        "P-curve inspects only the significant p-values: right-skew signals a real effect, flat signals no effect, left-skew signals p-hacking, which the small-study methods cannot detect.",
    ],
    [
        "A three-parameter selection model with a cut-point at p = 0.025 shows no bias, and the review declares the effect robust. What is the reviewer's best objection?",
        [
            "Selection models are invalid for supplement data",
            "The cut-point is a judgement call; the conclusion can flip at a different cut-point such as 0.05, so a single cut-point is not the last word",
            "Selection models require at least 100 studies to run at all",
            "The likelihood-ratio test is conservative and therefore definitive",
        ],
        [2],
        "The chapter shows the same data flipping from no bias at 0.025 to clear selection at 0.05; the corrected effect is valid only if the assumed filter is right, so sensitivity across cut-points is essential.",
    ],
    shuffle=True,
) }}
