# 3. Effect size, power and MDE

## Effect size
Imagine conversion goes from 12% to 13%. The absolute change is 1 percentage point (0.01). The relative change is (13%-12%)/12% = 8.33%.

The true treatment effect is the real difference in the population. We do not know it. We estimate it using our sample, and different samples can give different results.

## Beta and power
Beta is the chance of missing a real difference of a given size. A 0.1 percentage point difference is harder to detect than a 5 point difference, all else equal.

Power = 1-beta. Target power of 80% means we aim for a 20% chance of missing the chosen effect. It does not mean every possible real effect has the same chance of being missed.

More users and larger effects usually increase power. More noise and a lower alpha usually reduce it. We choose target power during planning; we cannot simply declare an existing test has 80% power.

## Minimum Detectable Effect (MDE)
MDE is the size of the difference a test is designed to detect with a chosen power. Smaller differences usually require more users. Effects below the MDE can still be detected, just with lower power. Choose a target that matters to the business.

Example planning inputs: baseline 12%, target 13%, two-sided alpha 5%, power 80%, equal groups. These are made-up planning values. Sample size calculation is our next lesson.

## Interview practice
- L1: Why does beta depend on effect size? Smaller differences are harder to detect.
- L2: 12% to 13%? 1 percentage point, 8.33% relative lift.
- L3: Detect 0.1 pp instead of 1 pp? We need many more users.
- L4: How do we reduce false positives without losing power? Set the target effect, baseline, variability and allocation, then increase sample size or improve precision.

Next: [Real landing page experiment](real-ab-testing/README.md).