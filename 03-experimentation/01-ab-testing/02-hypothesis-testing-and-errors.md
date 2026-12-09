# 2. Hypothesis testing and errors

Before comparing conversion rates, decide what question to test. Let pC and pT be the true conversion rates of control and treatment.

H0: pT = pC (no difference). H1: pT != pC (there is a difference). This is a two-sided test because either page could be better. Choose a one-sided test only if the question justifies it before seeing results.

## P-value and alpha
If H0 is true and the test assumptions hold, the p-value is the chance of getting a test statistic at least as extreme as the one observed.

With alpha = 0.05, p = 0.03 means reject H0; p = 0.08 means fail to reject H0. Neither decision proves what is true. The p-value is not the chance that H0 is true.

Alpha is the chosen false-positive risk when H0 is true, over repeated valid tests. Choose it before testing.

| Decision | H0 true | H0 false at a given effect |
|---|---|---|
| Reject H0 | Type I error (alpha) | Correct detection (1-beta, power) |
| Fail to reject H0 | Correct decision (1-alpha) | Type II error (beta) |

With alpha 5%, about 5 out of 100 repeated tests with no real effect would falsely reject H0. With beta 20% at a given real effect, about 20 out of 100 repeated tests would miss that effect. These are expected counts, not guarantees.

1-alpha is 95% here, also the confidence level of a matching confidence interval. Confidence level describes how often such intervals cover the true value over repeated samples. Neither alpha nor beta tells us the chance that our specific decision is wrong.

Why 5% and 20%? They are common choices, not rules. A false launch and a missed improvement can have different costs. Lowering alpha usually increases beta if sample size and effect stay fixed. More users can help reduce beta.

## Interview practice
- L1: Does p=0.03 mean H0 has a 3% chance of being true? No.
- L2: 30 misses out of 100 tests at the same real effect? Estimated beta 30%, power 70%.
- L3: Does p=0.08 prove no effect? No; check the confidence interval and what effect matters to the business.
- L4: How can we keep power when alpha falls to 1%? Increase sample size or improve precision at the same target effect.

Next: [Effect size and power](03-effect-size-and-power.md).