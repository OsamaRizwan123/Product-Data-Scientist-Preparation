# 1. Experiment design and integrity

## From a product question to an experiment
Suppose an e-commerce team wants to replace its landing page. Randomly assign eligible users to control (old page) or treatment (new page), then compare user conversion rates. Randomization helps balance observed and unobserved pre-treatment characteristics in expectation; it does not guarantee exact balance. Define eligibility, assignment unit, exposure, observation window, primary metric and guardrails before launch. A 50:50 allocation is a common choice.

Conversion rate = number of users who convert / number of users in the analysis population. If the metric is any conversion during the observation window, aggregate binary conversion indicators using MAX, not SUM or the latest event alone. Guardrails could include page latency or refunds, if measured.

## Assignment versus exposure
Assignment is the intended variant; exposure is the variant actually seen. They may disagree due to logging or implementation problems. Investigate rather than assume a cause.

- Intention-to-treat (ITT): analyze by original randomized assignment regardless of exposure. Preserves the assignment comparison when assignment and outcomes are correctly measured.
- Per-protocol: restrict to participants adhering to the assigned protocol. Exclusion can introduce selection bias, even when similar numbers are removed from both arms.
- As-treated: analyze by actual treatment received; may lose randomization.
- Triggered analysis: restrict to users eligible for a feature only if the trigger is defined and measured consistently and cannot be affected by treatment. For example, 40,000 of 100,000 Netflix users reach a feature; analyzing only those 40,000 can be biased if treatment changes who reaches it.

Repeated user records are not necessarily exact duplicates. Inspect group and page changes. Original assignment logs are preferable to inferring assignment from earliest recorded events. Cross-arm exposure can dilute or otherwise distort the assignment effect.

## Sample ratio mismatch (SRM)
Before comparing outcomes, check whether assignment counts match the planned allocation. For observed counts O and expected counts E, chi-square = sum((O-E)^2/E). For two groups and a fixed allocation, degrees of freedom = 1. A two-sided one-sample proportion z-test using the planned proportion is asymptotically equivalent (z squared equals chi-square).

Example: 600 vs 400 users under 50:50 gives expected 500 each, chi-square = 40, strong evidence of mismatch. A preselected SRM threshold such as 0.001 flags suspicious imbalance. A large p-value does not prove randomization or data quality; it only means this check did not detect imbalance. Do not confuse SRM p-values with treatment-effect p-values.

## Other integrity concepts (introductory; revisit later)
Simple randomization assigns independently; stratified randomization balances within pre-treatment strata; block randomization controls counts within blocks; cluster randomization assigns groups such as households. Covariate balance can be examined using standardized mean differences; CUPED or regression may improve precision using pre-treatment covariates. A/A tests compare identical experiences: at alpha 0.05, about 5% of correctly calibrated null tests reject in the long run. SUTVA includes no interference and well-defined treatment; a messaging feature may affect untreated contacts, violating no interference. Eligibility, instrumentation and ramp-up need further study.

## Interview practice
- L1: Why randomize users rather than sessions? To avoid repeated users switching variants and dependent observations.
- L2: Calculate expected counts for 10,000 users at 60:40. Answer: 6,000 and 4,000.
- L3: Equal mismatch counts in both arms: can we safely drop them? No; selection may depend on user behavior or treatment.
- L4: A marketplace experiment has spillovers between users. Consider cluster randomization, define the estimand, and account for within-cluster dependence.

Next: [Hypothesis testing](02-hypothesis-testing-and-errors.md).