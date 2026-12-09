# 1. Experiment design and data checks

## What are we testing?
An online store wants to test a new landing page. Randomly assign users to control (old page) or treatment (new page). Random assignment helps make the groups comparable on average, but does not guarantee they are identical.

Before launch, decide who can join, what unit to randomize (user or another unit), what page users should see, how long to measure them, and what metrics to track. A 50:50 split is common.

Conversion rate = users who converted / users in the group. If we measure whether a user converted at least once, use MAX across their 0/1 records. Guardrail metrics check for unwanted harm, such as slower pages or more refunds.

## Assignment vs exposure
Assignment means the page a user was supposed to see. Exposure means the page they actually saw. A mismatch may be caused by a logging or system problem; investigate before deciding.

- Intention-to-treat (ITT): compare users by their original assigned group, even if they saw the wrong page.
- Per-protocol: compare users who followed the experiment rules. Removing users can cause selection bias, even if equal numbers are removed from both groups.
- As-treated: compare users by the page they actually saw. This can lose the benefits of random assignment.
- Triggered analysis: analyze users who reach a feature, provided the treatment cannot change who reaches it and the trigger is measured consistently. For example, if 40,000 of 100,000 Netflix users reach a feature, restricting to 40,000 can be biased if the treatment changes who reaches it.

A repeated user ID is not always an exact duplicate. Check whether the group or page changed. Original assignment logs are better than guessing assignment from the first recorded event. Seeing both pages may weaken or change the measured effect.

## Sample Ratio Mismatch (SRM)
Check whether group sizes match the planned split before comparing results. Chi-square = sum((observed - expected)^2 / expected). With two groups, degrees of freedom = 1. A two-sided one-sample proportion z-test gives approximately the same p-value; z squared equals chi-square.

Example: 600 vs 400 users instead of 500 each gives chi-square = 40. This is strong evidence of a mismatch. A small p-value below a chosen threshold such as 0.001 flags a problem. A large p-value does not prove the experiment is valid.

## Other topics to revisit
Simple randomization assigns users independently. Stratified randomization splits within categories; block randomization controls counts within blocks; cluster randomization assigns groups such as households. Standardized mean differences check whether groups differ on earlier user characteristics. CUPED and regression can use earlier data to improve precision. A/A testing compares identical experiences; about 5% of valid null tests reject at alpha 5%. SUTVA includes no interference between users and a well-defined treatment: a messaging feature might affect untreated contacts. Eligibility, tracking and gradual rollout need more study.

## Interview practice
- L1: Why randomize users rather than sessions? To avoid users switching groups and treating their sessions as independent.
- L2: Expected counts for 10,000 users at 60:40? 6,000 and 4,000.
- L3: Can we drop equal numbers of mismatches safely? Not necessarily; the removed users may differ.
- L4: How would you handle spillovers in a marketplace? Consider cluster randomization, define the effect you want to measure, and account for dependence within clusters.

Next: [Hypothesis testing](02-hypothesis-testing-and-errors.md).