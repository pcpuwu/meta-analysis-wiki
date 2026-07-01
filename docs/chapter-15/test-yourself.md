# Chapter 15 — Test Yourself

Check your grasp of the robvis data format, weighted versus unweighted summary bars, the RoB-2 traffic-light plot, and how RoB-2 differs from ROBINS-I.

{{ multi_qcm(
    [
        "By default, robvis summary bars are weighted by study precision. What does the weighted plot show that the unweighted one does not?",
        [
            "The proportion of information at each risk level rather than the proportion of studies",
            "The alphabetical order of the studies",
            "The publication year of each trial",
            "The raw count of domains assessed per study",
        ],
        [1],
        "With weighting on, each bar reflects the proportion of information at each risk level, matching Cochrane guidance, whereas the unweighted plot counts every study equally.",
    ],
    [
        "A meta-analysis pools observational cohort studies but presents their risk of bias using a RoB-2 summary plot. What is the reviewer error to flag?",
        [
            "RoB-2 is for randomised trials with three judgment levels; non-randomised studies need ROBINS-I with its four levels, so this is a wrong-template category error",
            "RoB-2 cannot be plotted as a summary bar chart",
            "Cohort studies never need a risk-of-bias assessment",
            "The Weight column should have been omitted for observational data",
        ],
        [1],
        "RoB-2 is the tool for randomised trials, while ROBINS-I is for non-randomised studies of interventions, so pooling cohorts under a RoB-2 plot mislabels the tool for the design.",
    ],
    [
        "In a RoB-2 traffic-light plot, a study is green on four of five domains but red on one domain, and its Overall dot is red. Is this correct?",
        [
            "No, the Overall should be green because most domains are low",
            "Yes, RoB-2 aggregation makes a study High overall if any single domain is High",
            "No, the Overall should be yellow to average the domains",
            "Yes, but only because that domain carries extra weight",
        ],
        [2],
        "Under RoB-2 a study is Low overall only if every domain is low and goes High if any domain is high, so one red domain correctly sinks the Overall to red.",
    ],
    [
        "The weighted summary plot looks tidy and green while the unweighted version looks noticeably redder. What does this pattern tell an auditor?",
        [
            "The large, high-weight studies are the low-risk ones and the high-risk studies are small, which is reassuring",
            "The big, influential studies are the biased ones steering the pooled effect",
            "The two plots must have used different data files",
            "The risk-of-bias tool was applied incorrectly",
        ],
        [1],
        "When the weighted plot is greener than the unweighted one, the low-risk studies carry the most weight and the high-risk studies are small, so the pool is not being driven by biased evidence.",
    ],
    shuffle=True,
) }}
