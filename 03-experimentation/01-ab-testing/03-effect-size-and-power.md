# Chapter 3 — Effect size, statistical power and MDE

## 1. Why plan before running an experiment?

Chapter 2 explained how to decide whether a difference is statistically significant. But a test can miss a real improvement if it has too few users. Before launch, we need to decide what size of change matters and how reliably we want to detect it.

## 2. Effect size

Suppose an online store has a baseline conversion rate of 12%. We hope a new page increases it to 13%.

Absolute effect = 13% - 12% = 1 percentage point (0.01).

Relative lift = (13%-12%)/12% = 8.33%.

| Baseline | Treatment | Absolute effect | Relative lift |
|---:|---:|---:|---:|
| 12% | 12.1% | 0.1 pp | 0.83% |
| 12% | 13% | 1 pp | 8.33% |
| 12% | 17% | 5 pp | 41.67% |

A percentage point is a direct difference between percentages. Relative lift measures change compared with the starting value.

The true effect is the unknown difference in population conversion rates. The observed effect is the difference measured in our sample. A real 1 pp effect might appear as 0.5 pp or 1.5 pp in different samples because of chance.

Effect size can also be a difference in average revenue, retention or time spent. Standardized effect sizes express a difference relative to variability; for example Cohen's d divides a mean difference by a pooled standard deviation. The right measure depends on the metric.

## 3. Beta and statistical power

Imagine the true control conversion is 12% and the true treatment conversion is 13%. We repeat the same experiment many times, with new randomly assigned users each time. Suppose 80 of 100 experiments detect a difference and 20 miss it. The estimated power is 80%, and estimated beta is 20%.

Beta = probability of failing to reject H0 at a specified real effect.

Power = 1-beta = probability of rejecting H0 at that effect.

Why specify the effect? A small difference is harder to separate from random noise than a large difference. With the same sample size and test, a 0.1 pp effect generally has lower power than a 1 pp effect, which has lower power than a 5 pp effect.

80% power does not mean there is an 80% chance the feature works. It means that if the chosen real effect exists, the planned test detects it about 80% of the time under its assumptions.

## 4. What changes power?

| Change, all else equal | Effect on power | Why |
|---|---|---|
| More users | Increases | Less sampling noise |
| Larger true effect | Increases | Signal is easier to see |
| More outcome variability | Decreases | More noise |
| Lower alpha | Decreases | Harder to reject H0 |
| More balanced groups (similar variance and cost) | Often increases | More efficient use of users |

Standard error often falls in proportion to 1/sqrt(n). Four times as many independent users gives about half the standard error, not one quarter.

Why not choose alpha 1% and beta 1% every time? That would be desirable in some cases, but may need far more users, time or money. The costs of false positives and missed improvements guide the choice.

## 5. Minimum Detectable Effect (MDE)

MDE is the size of a real effect that a planned test can detect with the chosen power, given the baseline, sample size, alpha and other design assumptions.

If we choose a target effect of 1 pp and power of 80%, we can calculate how many users we need. If the number of users is already fixed, we can instead calculate the MDE for that sample size.

MDE is not a hard cutoff: a smaller effect can still be significant, just less often. It is also not automatically the smallest effect worth launching. The business may require a 1 pp improvement to cover costs, but a test with limited traffic might only be able to reliably detect 2 pp.

### Choosing a meaningful target

Suppose the page reaches 100,000 users per month. A 1 pp improvement would mean about 1,000 extra conversions per month if traffic and the effect remain stable. If each extra conversion adds $5 in contribution, that is $5,000 per month before extra costs. These are hypothetical numbers. Business value helps decide what target effect is worth testing.

## 6. How the design inputs fit together

| Input | Example | Meaning |
|---|---|---|
| Baseline | 12% | Expected control conversion |
| Target effect | +1 pp | Difference we want to detect |
| Alpha | 5% | False-positive risk under H0 |
| Power | 80% | Detection chance at the target effect |
| Allocation | 50:50 | Share assigned to each group |
| Test | Two-sided | Detect increases or decreases |

These inputs allow us to calculate required sample size for a standard independent two-proportion test. We will do that calculation in the next lesson, then apply it to the real dataset. The example baseline is not a measured result from that dataset.

As a rough planning rule, when baseline and other settings stay similar, required sample size scales approximately with 1/effect^2. Halving the target effect can require about four times as many users. This is an approximation, not an exact sample-size formula.

## 7. Common mistakes

- Confusing relative lift with percentage points.
- Choosing MDE after seeing the outcome.
- Assuming every real effect has 80% power.
- Treating a non-significant result as proof of no effect.
- Calling the observed effect the true effect.
- Reporting observed post-hoc power as if it independently validates a p-value. For a completed test, the effect estimate and confidence interval are more useful; design sensitivity can be assessed at a meaningful effect chosen independently of the observed result.

## Interview questions and answers

### Level 1 — Basics

**1. What is effect size?** The size of the difference or relationship we want to measure.

**2. What is beta?** The chance of missing a specified real effect.

**3. What is statistical power?** The chance of detecting that effect with the planned test.

**4. What is MDE?** The effect size detectable at a chosen power under a given design.

**5. Why does power depend on effect size?** Smaller effects are harder to separate from sampling noise.

**6. Is 80% power compulsory?** No. Choose it based on risk, value and resources.

### Level 2 — Calculations

**7. Conversion moves from 12% to 13%. Absolute and relative lift?** 1 pp and 8.33%.

**8. Conversion moves from 2% to 3%. Absolute and relative lift?** 1 pp and 50%.

**9. Power is 90%. Beta?** 10% at the specified effect.

**10. 30 of 100 repeated experiments miss the same real effect. Estimated power?** 70%.

**11. Sample size increases fourfold. What happens to SE?** It roughly halves for independent observations with the same variance.

**12. Target effect halves. Rough sample size change?** About four times as many users if other settings remain similar.

**13. 100,000 monthly users, 0.5 pp improvement. Extra conversions?** About 500 per month, assuming the effect and traffic stay stable.

### Level 3 — Product scenarios

**14. The business wants to detect a 0.1 pp lift rather than 1 pp. What changes?** Sample size rises sharply, roughly 100 times under the simple inverse-square approximation.

**15. A team has low traffic. How can it improve power?** Extend the planned test, improve metric precision, use suitable pre-test covariates, or choose a larger target effect if it still answers the business question.

**16. Why choose a baseline before calculating sample size?** Binary outcome variability depends on the baseline rate.

**17. Can a result smaller than the MDE be significant?** Yes. MDE describes a target detection probability, not a minimum possible significant result.

**18. A test has 80% power and p=0.2. Does that mean there is a 20% chance we missed an effect?** No. Beta is conditional on a specified true effect, not the probability that this particular result is a miss.

**19. A team wants to test a risky payment change. How choose alpha and power?** Consider the cost of false launches, missed benefits, user harm and traffic. A stricter alpha may require more users to keep power.

### Level 4 — Hard product data science scenarios

**20. Two products have baselines of 1% and 50%. Both target +1 pp. Same sample size?** Not generally. Binary variance p(1-p) differs, so the sample-size needs differ.

**21. A manager asks for 95% power and alpha 1% with the same traffic and MDE. Is it possible?** Not necessarily. Both targets make the design more demanding. Increase traffic, improve precision or revisit the target effect.

**22. A test is non-significant with an interval from -0.1 pp to +0.2 pp. The business needs +1 pp. What can we say?** Under the interval assumptions, the data are inconsistent with a +1 pp benefit at the stated confidence level. This is more useful than simply saying p>0.05.

**23. Why is post-hoc power based on the observed effect not a good explanation for a non-significant result?** It mostly repeats information from the test statistic and p-value. Use the interval and power at an independently meaningful effect instead.

**24. A marketplace test randomizes cities, not users. Can you use the number of users as independent sample size?** No. Users within a city may be related. Power must account for the number of clusters, their sizes and within-cluster correlation.

**25. How would you choose MDE for a new checkout flow?** Estimate the baseline from suitable historical data, translate conversion changes into business value, consider costs and guardrails, then check whether traffic can support the target at the chosen alpha and power.

**26. A test was planned for +1 pp but the observed effect is +0.4 pp and significant. What next?** Report the estimate and interval. Check whether the smaller effect is still valuable. The MDE does not decide the launch by itself.

Next: sample-size calculation, then [the real landing page experiment](real-ab-testing/README.md).
