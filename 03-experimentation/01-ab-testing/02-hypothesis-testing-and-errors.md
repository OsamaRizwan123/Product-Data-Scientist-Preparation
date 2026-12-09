# Chapter 2 — Hypothesis testing, p-values and errors

## 1. Why do we need a statistical test?

In Chapter 1, 100 of 1,000 control users and 120 of 1,000 treatment users converted. The observed rates are 10% and 12%. Even if the pages are equally good, random groups may have different results. A statistical test helps us judge whether the observed difference is unusually large under the assumption of no real effect.

The true population conversion rates are unknown. We estimate them using sample conversion rates. A sample estimate is not the same as the true value.

## 2. Set the hypotheses

Let pC and pT be the true conversion probabilities of control and treatment.

- Null hypothesis H0: pT = pC (no difference).
- Alternative hypothesis H1: pT != pC (a difference exists).

This is a two-sided test: either an increase or decrease matters. A one-sided test focuses on one direction, such as pT > pC, with a null of pT <= pC. Choose the direction before looking at outcomes. Do not switch to one-sided just to obtain a smaller p-value.

## 3. Understand sampling noise and the test statistic

A conversion is a binary outcome: 1 or 0. For independent users with conversion probability p, its variance is p(1-p). The standard error of a sample conversion rate is approximately sqrt(p(1-p)/n). Standard error describes how much the sample estimate would vary across repeated samples.

For two independent groups, the two-proportion z-test uses the pooled rate under H0:

pooled p = (conversions in both groups) / (users in both groups)

SE under H0 = sqrt(pooled p * (1-pooled p) * (1/nC + 1/nT))

z = (observed treatment rate - observed control rate) / SE

Using the example: pooled p = 220/2000 = 0.11. SE = sqrt(0.11 * 0.89 * 0.002) = 0.01399. z = 0.02/0.01399 = 1.43. The difference is about 1.43 standard errors away from zero.

The normal approximation needs enough successes and failures and independent analysis units. Small counts or clustered users may need different methods.

## 4. What is a p-value?

Assume H0 is true and the test assumptions hold. The p-value is the chance of observing a test statistic at least as extreme as ours.

For a two-sided z-test: p-value = 2 * P(Z >= abs(z)), where Z follows a standard normal distribution under the null.

For z = 1.43, p is about 0.153. A difference this extreme is not especially unusual under H0.

If p = 0.03, results at least this extreme would occur about 3% of the time under the null in repeated valid tests. This does NOT mean H0 has a 3% chance of being true, or the treatment has a 97% chance of working.

```python
from math import sqrt
from scipy.stats import norm
n_c, n_t = 1000, 1000
x_c, x_t = 100, 120
p_c, p_t = x_c/n_c, x_t/n_t
pooled = (x_c+x_t)/(n_c+n_t)
se = sqrt(pooled*(1-pooled)*(1/n_c+1/n_t))
z = (p_t-p_c)/se
p_value = 2*norm.sf(abs(z))
print(z, p_value)
```

This code is a made-up teaching example, not a result from the real dataset.

## 5. Significance level (alpha)

Alpha is the chosen long-run false-positive risk when H0 is true. A valid test controls this risk at or below alpha. Choose it before testing.

| p-value | Alpha | Decision |
|---:|---:|---|
| 0.03 | 0.05 | Reject H0 |
| 0.08 | 0.05 | Fail to reject H0 |
| 0.03 | 0.01 | Fail to reject H0 |

At alpha 0.05, our example p = 0.153 means we fail to reject H0. We do not say that the pages are proven equal.

## 6. Type I and Type II errors

There are two possible realities and two possible decisions.

| Decision | H0 true (no effect) | H0 false (a real effect of a given size) |
|---|---|---|
| Reject H0 | Type I error (alpha) | Correct detection (1-beta) |
| Fail to reject H0 | Correct non-rejection (1-alpha) | Type II error (beta) |

Type I: we claim a difference exists when there is none. Type II: we miss a difference that really exists. A two-sided Type I error is a false claim of a difference, not necessarily a false claim of improvement.

Imagine repeating 100 experiments where there is no real difference. With alpha 5%, about five false rejections are expected. The other 95 correctly do not reject H0 (for an exactly calibrated test).

Now imagine repeating 100 experiments where a particular real effect exists. If beta is 20% at that effect, about 20 experiments miss it and 80 detect it. The 80% is statistical power.

Alpha and beta refer to different realities. They do not add up to 100%. Neither tells us whether our particular decision is wrong.

Why choose 5% and 20%? These are common design choices, not laws. False launches may be expensive; missed improvements also have a cost. At fixed sample size and effect, lowering alpha generally raises beta. More users can help reduce both risks.

## 7. Confidence level and confidence intervals

1-alpha is the correct non-rejection probability under H0 for an exactly calibrated test. It is also the confidence level of a corresponding confidence interval, but the interval has a different interpretation: if we repeat the sampling process many times, about 95% of 95% confidence intervals will cover the true effect.

A simple large-sample interval for the difference uses the unpooled standard error:

SE = sqrt(pC_hat*(1-pC_hat)/nC + pT_hat*(1-pT_hat)/nT)

95% CI = observed difference +/- 1.96 * SE.

For the example, SE is about 0.01399, so the interval is about -0.0074 to 0.0474, or -0.74 to +4.74 percentage points. Zero is inside the interval. The data are compatible with harm, no effect and improvement.

This simple interval is an approximation. A confidence interval and hypothesis test agree exactly when the interval is constructed by inverting that same test; pooled and unpooled approximations can differ near the cutoff.

## 8. Statistical vs business significance

A large sample can detect a tiny difference that is not worth the engineering cost. A small sample can miss a valuable effect. Report the estimated effect, confidence interval, p-value, guardrails and business impact together.

Do not repeatedly check a fixed-horizon test and stop when p drops below 0.05. This can increase the false-positive rate. Testing many metrics or segments also creates more chances for false positives. Sequential testing and multiple-testing methods will be covered later.

## Interview questions and answers

### Level 1 — Basics

**1. What is H0?** The claim tested as the starting assumption, often no difference.

**2. What is H1?** The alternative claim, such as a difference in conversion.

**3. What is a p-value?** The chance of a test statistic at least as extreme as observed under H0 and the test assumptions.

**4. What is alpha?** The chosen false-positive risk under H0 over repeated valid tests.

**5. What is Type I error?** Rejecting a true H0.

**6. What is Type II error?** Failing to reject a false H0.

**7. What is power?** 1-beta, the chance of detecting a specified real effect.

**8. What is 1-alpha?** Correct non-rejection probability under H0 for an exactly calibrated test; also the confidence level of a corresponding interval.

### Level 2 — Calculations

**9. p=0.03, alpha=0.05. Decision?** Reject H0.

**10. p=0.03, alpha=0.01. Decision?** Fail to reject H0.

**11. Alpha=5%, 1,000 independent valid null experiments. Expected false positives?** 50.

**12. Beta=0.2. Power?** 80% at the specified effect.

**13. z=2.0 in a two-sided test. Approximate p?** 0.0455, significant at 5%.

**14. Effect=2 pp, SE=1 pp. Approximate 95% interval?** 2 +/- 1.96 pp = [0.04,3.96] pp.

**15. 100/1,000 vs 120/1,000 conversions. Is the result significant at 5%?** No; two-sided pooled z-test gives p about 0.153.

### Level 3 — Product scenarios

**16. p=0.08. Does the feature have no effect?** Not necessarily. Check the effect estimate, interval and power.

**17. p=0.001 but conversion improves by only 0.01 pp. Launch?** Not on p alone. Compare business value, costs and guardrails.

**18. A manager wants to change from two-sided to one-sided after seeing results. Agree?** No; the change is driven by the outcome and can inflate false positives.

**19. A test is significant on day 2 but was planned for 14 days. Stop?** Follow the planned stopping rule or a valid sequential method.

**20. Why not accept H0 when p is large?** A large p-value may reflect limited information, not proof of equality.

**21. A 95% interval contains zero. What does it mean?** Zero is compatible with the data under that interval method; the corresponding two-sided test does not reject at 5%.

### Level 4 — Hard product data science scenarios

**22. Does p=0.03 mean a 3% chance of a Type I error in this experiment?** No. It is conditional on H0; the chance that H0 is true given the data requires other assumptions.

**23. Twenty independent null metrics are tested at alpha 5%. Chance of at least one false positive?** 1-0.95^20, about 64.2%. Use a planned primary metric and suitable multiple-testing control.

**24. A test uses sessions as independent observations even though users have many sessions. What is wrong?** Within-user outcomes may be related. Standard errors can be too small. Analyze at the proper unit or use dependence-aware methods.

**25. How would you show two versions are practically equivalent?** Define a meaningful equivalence margin in advance and use an equivalence test, such as two one-sided tests. Failure to reject a difference is not enough.

**26. Why does reducing alpha increase beta at fixed sample size?** A stricter rejection threshold makes both false and true effects harder to detect.

**27. How would you explain a non-significant positive result to leadership?** State the estimate and interval, explain that the evidence is not strong enough to establish a difference, and discuss whether meaningful benefit or harm remains plausible.

Next: [Chapter 3 — Effect size and power](03-effect-size-and-power.md).
