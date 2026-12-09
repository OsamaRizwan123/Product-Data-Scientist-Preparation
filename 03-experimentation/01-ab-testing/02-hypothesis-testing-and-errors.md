# 2. Hypothesis testing and errors

After defining the population and checking assignment integrity, specify the question before looking at treatment outcomes.

Let pC and pT be population conversion probabilities. H0: pT = pC. H1: pT != pC (two-sided). A one-sided test is appropriate only for a justified directional question specified in advance; do not choose direction after seeing results.

## P-value and significance level
A p-value is the probability, assuming H0 and the test assumptions, of a test statistic at least as extreme as observed. With p = 0.03 and alpha = 0.05, reject H0. With p = 0.08, fail to reject H0. Failure to reject is not proof of equality. A p-value is not the probability H0 is true or that the decision is wrong.

Alpha is the chosen long-run Type I error probability under the null for a correctly calibrated test (or an upper bound for conservative tests). Choose it before analysis.

## Four possible outcomes

| Decision | H0 true | H0 false at specified effect |
|---|---|---|
| Reject H0 | Type I error (alpha) | Correct detection (1-beta, power) |
| Fail to reject H0 | Correct non-rejection (1-alpha) | Type II error (beta) |

For alpha 5% and target beta 20%, the corresponding probabilities are 95% correct non-rejection under the null and 80% power at the design effect. The 95% is also the confidence level of a corresponding confidence interval, but confidence interval coverage is a distinct interpretation. Neither alpha nor beta is the posterior probability that a particular decision is wrong.

Example: repeat 100 experiments under a true null; about five false rejections are expected at alpha 5%. Repeat 100 experiments under a specified nonzero effect with beta 20%; about 20 miss the effect. These are expected frequencies, not guaranteed counts.

Why 5% and 20%? They are conventions, not laws. False launches and missed opportunities have different costs. Choose tolerances based on consequences and resources. At fixed sample size and effect, reducing alpha generally increases beta. Increasing sample size can compensate.

## Interview practice
- L1: Does p=0.03 mean 3% probability H0 is true? No.
- L2: 30 misses in 100 repeated experiments at the same nonzero effect imply estimated beta 30% and power 70%.
- L3: A new checkout has p=0.08. Can we conclude it has no effect? No; inspect the confidence interval and practical effect threshold.
- L4: A risky launch requires alpha 1% instead of 5%. Explain how to preserve power: increase sample size or improve precision, while maintaining the same target effect.

Next: [Effect size and power](03-effect-size-and-power.md).