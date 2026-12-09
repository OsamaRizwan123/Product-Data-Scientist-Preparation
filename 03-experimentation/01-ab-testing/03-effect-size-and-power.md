# 3. Effect size, power and minimum detectable effect

Hypothesis testing tells us how to make a decision. Experiment design asks whether we have enough information to detect a meaningful change.

## Effect size
For a hypothetical baseline conversion rate of 12% and treatment rate of 13%, the absolute effect is 1 percentage point (0.01); relative lift is (13%-12%)/12% = 8.33%. Do not confuse percentage points and percent lift.

The true treatment effect is the underlying population difference, unknown to us. The observed effect is estimated from a sample. Sampling variability can make a real effect look small or a null effect look large.

## Beta and power
Beta is the probability of failing to reject H0 at a particular true nonzero effect. A difference of 0.1 percentage points is harder to detect than 5 points, all else equal. Power = 1-beta. A target of 80% power means a 20% miss probability at the design effect, not for every possible nonzero effect.

Larger sample sizes and larger true effects generally increase power; higher variability and stricter alpha generally reduce it. We choose target power, not the actual beta of an existing dataset.

## MDE and sample size
Minimum detectable effect (MDE) is the effect magnitude a specified design can detect with the target power, given assumptions. In planning, choose a meaningful target effect and calculate the required sample size. A smaller target effect needs more observations. The MDE is not a hard cutoff below which detection is impossible, nor necessarily the minimum economically worthwhile effect.

Illustrative design: baseline 12%, target 13%, two-sided alpha 0.05, target power 0.80, equal allocation. These inputs are sufficient for a standard independent two-proportion sample-size approximation. The actual calculation is the next lesson; do not confuse this hypothetical baseline with measured case-study outcomes.

## Interview practice
- L1: Why must beta be tied to an effect? Detection probability varies with effect magnitude.
- L2: Convert 12% to 13% into absolute and relative lift: 1 pp and 8.33%.
- L3: Business wants to detect 0.1 pp instead of 1 pp. Expect much larger sample requirements.
- L4: Explain how to design an experiment with a stricter false-positive tolerance while retaining power. Specify the target effect, baseline, variance, allocation and sample size before launch.

Apply these ideas in the [landing page case study](real-ab-testing/README.md).