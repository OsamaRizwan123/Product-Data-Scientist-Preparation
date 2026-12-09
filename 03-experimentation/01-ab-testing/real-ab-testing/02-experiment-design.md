# 2. Reconstructed experiment design

After checking the data, decide how to test before looking at group conversion rates. This is an old dataset, so these are our study choices, not confirmed settings from the original experiment.

| Parameter | Choice |
|---|---|
| Product question | Does the new landing page change conversion? |
| Unit | User |
| Primary metric | Users with any observed conversion / users in arm |
| Population | Approximate ITT from earliest recorded group |
| Allocation | Assumed 50:50 |
| H0 | pT = pC |
| H1 | pT != pC |
| Direction | Two-sided |
| Alpha | 0.05 |
| Confidence level | 0.95 |
| Target power | 0.80 (illustrative planning target) |
| Baseline | 0.12 (hypothetical, not measured) |
| Target effect | 0.01 absolute (illustrative, not finalized business MDE) |

The five columns do not let us check other metrics, such as page speed. The data cover about 22 days, but we do not know how long each user was meant to be tracked.

The illustrative target is a move from 12% to 13%, equivalent to 1 percentage point or 8.33% relative lift. Alpha controls false positives under the null; target beta 20% controls missed detection at the specified design effect. Neither tells us the chance that our specific decision is wrong.

## Next steps (not yet completed)
Calculate required sample size under the illustrative assumptions and compare it with 145,294 and 145,290 available users. Then examine outcome rates, estimate absolute and relative effects with uncertainty, conduct the two-sided test, and compare with a matched-exposure sensitivity analysis. Check whether the result is statistically significant and whether it matters to the business. We have not compared conversion rates or chosen a winner.

See [effect size and power](../03-effect-size-and-power.md) for the conceptual foundation.

[Run the Python code in the Jupyter notebook](landing-page-ab-test.ipynb).
