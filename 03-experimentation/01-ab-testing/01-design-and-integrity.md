# Chapter 1 — A/B testing from the beginning

## 1. Why do companies run experiments?

Imagine an online store changes its landing page. Last week 10% of visitors bought something; this week 12% bought something. Did the new page cause the improvement? We cannot tell from those numbers alone. A sale, a holiday, different visitors or a competitor's price change might explain it.

An A/B test runs two experiences at the same time and randomly assigns users to them. This helps separate the effect of the change from other factors.

| Group | Experience | Users | Buyers | Conversion |
|---|---|---:|---:|---:|
| A (control) | Old page | 1,000 | 100 | 10% |
| B (treatment) | New page | 1,000 | 120 | 12% |

The observed difference is 2 percentage points. The relative lift is 20%. These are made-up numbers. We still need to check whether chance could explain the difference; Chapter 2 explains how.

## 2. How random assignment works

Random assignment means each eligible user has a known chance of entering each group. With a 50:50 split, each user has a 50% chance of entering either group. In practice, a stable hash of user ID and experiment ID can keep the user in the same group on later visits.

Random assignment helps balance factors such as age, device, buying habits and even factors we cannot measure. It balances them on average over repeated assignments, not perfectly in every experiment. It is not the same as randomly sampling users from the whole world: a valid experiment on existing customers may not apply to new customers.

### Types of randomization

| Method | How it works | Example |
|---|---|---|
| Simple | Assign each unit independently | Flip a fair coin for each user |
| Stratified | Split users within pre-existing categories | Randomize separately on iOS and Android |
| Block | Randomize within blocks with fixed group counts | Each block of 10 users contains 5 per group in random order |
| Cluster | Assign whole groups together | Randomize households or stores |

These methods are introduced here; their detailed design and analysis will be covered later.

## 3. Design the experiment before looking at results

| Decision | Meaning | Landing page example |
|---|---|---|
| Business question | What decision are we trying to make? | Should we replace the old page? |
| Eligibility | Who can join? | Visitors eligible for the page |
| Randomization unit | What gets assigned? | User ID |
| Allocation | What share enters each group? | 50:50 |
| Primary metric | Main measure of success | User conversion rate |
| Secondary metric | Extra information | Add-to-cart rate |
| Guardrail | Measure of possible harm | Page speed, refunds |
| Observation window | How long each user is measured | Seven days after assignment, for example |

Define the numerator and denominator. User conversion rate = users who bought at least once / eligible assigned users measured. Session conversion rate is a different metric. A user who visits five times should not automatically count five times in a user-level test.

Example: three users have conversion records [0,1,0], [0,0], [1,1]. Taking MAX for each user gives [1,0,1], so user conversion is 2/3. SUM would count events rather than people. Keeping the latest row would incorrectly mark the first user as not converted.

## 4. Assignment vs exposure

Assignment is what the user was supposed to receive. Exposure is what they actually saw.

| User | Assigned group | Page seen | Converted |
|---|---|---|---:|
| 101 | Control | Old | 0 |
| 102 | Control | New | 1 |
| 103 | Treatment | New | 1 |
| 104 | Treatment | Old | 0 |

Users 102 and 104 have mismatches. Possible causes include logging errors, bugs or changes across sessions. The data alone do not prove the cause.

Three ways to analyze the example:

| Method | Control conversion | Treatment conversion | What it compares |
|---|---:|---:|---|
| Intention-to-treat (ITT) | 1/2 | 1/2 | Original assignment |
| Per-protocol (simple example) | 0/1 | 1/1 | Users who followed the rules |
| As-treated | 0/2 | 2/2 | Page actually seen |

Notice how the answer changes. ITT is usually the main comparison because it keeps the original random assignment. Removing users can introduce selection bias even when equal numbers are removed. For example, if a slow new page causes impatient users to leave before exposure is logged, removing those users hides part of the harm. As-treated and per-protocol analyses can be useful as extra checks but do not automatically give causal effects.

If a user appears in both groups, look for the original assignment log. Using the first recorded group is only a fallback assumption. If the outcome is any conversion during a fixed window, MAX across valid records is sensible. Do not count events outside the window.

## 5. Sample Ratio Mismatch (SRM)

SRM means the observed group sizes are unusually different from the planned split. Check this before testing the outcome.

Example: 1,000 users should split 50:50, but we observe 600 and 400. Expected counts are 500 each.

Chi-square statistic = sum((observed - expected)^2 / expected).

For control: (600-500)^2/500 = 20. For treatment: (400-500)^2/500 = 20. Total = 40. Degrees of freedom = 2-1 = 1. The p-value is about 2.54e-10, strong evidence against the planned allocation.

```python
from scipy.stats import chisquare
stat, p = chisquare([600, 400], f_exp=[500, 500])
print(stat, p)
```

A threshold such as 0.001 is often used as a strict SRM alert; choose it in advance. If p is below the threshold, investigate assignment, missing logs, filters, bots and data joins. Do not simply rebalance the data or continue as if nothing happened.

For two groups, the one-sample proportion z-test uses z = (observed proportion - planned proportion) / sqrt(planned proportion * (1-planned proportion)/N). Its squared statistic equals the Pearson chi-square statistic, and the two-sided p-values agree under the normal approximation.

Passing SRM does not prove the experiment is valid. Both groups could have equally broken logging. The SRM p-value tests group sizes, not conversion rates. If assignment uses a design with fixed counts or clusters, use a check suited to that design.

## 6. Other checks and ideas to revisit

- A/A test: both groups see the same experience. Repeated valid tests should reject a true null about 5% of the time at alpha 5%. One significant A/A test alone is not proof of a bug.
- Covariate balance: compare pre-test characteristics such as past spending. Standardized mean differences measure differences relative to spread. CUPED and regression can use pre-test information to reduce noise.
- Triggered analysis: if 40,000 of 100,000 Netflix users reach a feature, analyzing those 40,000 can improve precision only when the trigger is defined consistently and unaffected by treatment. Otherwise the filter can bias the result.
- Interference: one user's treatment can affect another user. A new messaging feature can affect untreated contacts. SUTVA includes no interference and a well-defined treatment. Cluster designs may help.
- Eligibility, event tracking and gradual rollout: define who enters, check that assignment and outcome logs work, and increase traffic safely. We will study these in more detail later.

## 7. Practical connection

The [landing page case study](real-ab-testing/README.md) applies these checks to real data. The [notebook](real-ab-testing/landing-page-ab-test.ipynb) shows the code. Chapter 2 explains how to test a difference once the design and data checks are clear.

## Interview questions and answers

### Level 1 — Basics

**1. What is an A/B test?** A randomized comparison of two experiences to estimate the effect of a change.

**2. Why not compare before and after?** Other things may change over time, so we cannot isolate the effect.

**3. What is control?** The reference experience. Treatment is the changed experience.

**4. Why randomize?** To make groups comparable in expectation and reduce confounding.

**5. What is a guardrail metric?** A metric that checks for unwanted harm, even if the main metric improves.

**6. What is the difference between assignment and exposure?** Intended group versus actual experience.

### Level 2 — Calculations

**7. 200 of 2,000 users convert. What is conversion?** 10%.

**8. Conversion rises from 10% to 12%. What is lift?** 2 percentage points absolute, 20% relative.

**9. A 60:40 test has 10,000 users. Expected counts?** 6,000 and 4,000.

**10. A 50:50 test has 520 and 480 users. Chi-square?** Expected 500 each; 400/500 + 400/500 = 1.6. With one degree of freedom p is about 0.206; no SRM at 0.001.

**11. A user has conversion flags 1,0,1. What is their any-conversion outcome?** MAX = 1, not 2 or three separate users.

### Level 3 — Product scenarios

**12. Why randomize by user rather than session?** Users may return and see both versions; their sessions are also related. Match the unit to the product and analysis.

**13. Both arms have equal numbers of wrong-page records. Can we remove them?** Not automatically. The reasons for removal may depend on treatment or behavior.

**14. SRM is significant but conversion improves. Launch?** Investigate and resolve the data or assignment issue before trusting the result.

**15. SRM passes. Is the test definitely valid?** No. Check tracking, exposure, eligibility and other design assumptions.

**16. A new page improves conversion but slows loading. What next?** Review the guardrail, size and uncertainty of both effects, and business costs before deciding.

**17. Why might a 50:50 split be preferred?** For similar outcome variance and costs, it often gives good precision for a fixed total sample. Other splits can be justified by risk or cost.

### Level 4 — Hard product data science scenarios

**18. A feature is visible only after checkout starts, and treatment changes checkout starts. Can we analyze starters only?** No, not as an unbiased randomized comparison. Starting checkout is affected by treatment. Use the original assigned population or design a valid pre-treatment trigger.

**19. Drivers and riders affect each other in a marketplace. How would you test pricing?** Consider geographic or time-based clusters, spillovers, the target effect and cluster-aware analysis. Individual randomization may not capture market-wide effects.

**20. Assignment logs are missing and users appear in both arms. What do you do?** Recover the original logs if possible, check timestamps and tracking, state any fallback assumptions, compare sensitivity analyses, and avoid claiming a clean causal estimate if assignment cannot be trusted.

**21. A/A tests reject 15 out of 100 times at alpha 5%. What would you check?** Test calibration, dependence, repeated peeking, logging and whether the A/A groups truly receive identical experiences. Also assess sampling variation in the rejection count.

**22. The treatment group has more high-spending users before launch. Does that prove randomization failed?** No; chance imbalance is possible. Check assignment and pre-test balance, use planned covariate adjustment if suitable, and avoid outcome-driven exclusions.

Next: [Chapter 2 — Hypothesis testing](02-hypothesis-testing-and-errors.md).
