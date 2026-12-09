# 2. Reconstructed experiment design

After checking data integrity, define the analysis before inspecting group conversion rates. Because the data are historical, these are educational reconstruction choices rather than original pre-registration.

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

Secondary and guardrail metrics cannot be evaluated from these five fields. The observed window is about 22 days; individual follow-up may differ and the original observation-window definition is unknown.

The illustrative target is a move from 12% to 13%, equivalent to 1 percentage point or 8.33% relative lift. Alpha controls false positives under the null; target beta 20% controls missed detection at the specified design effect. Neither describes the probability that a particular decision is wrong.

## Next steps (not yet completed)
Calculate required sample size under the illustrative assumptions and compare it with 145,294 and 145,290 available users. Then examine outcome rates, estimate absolute and relative effects with uncertainty, conduct the two-sided test, and compare with a matched-exposure sensitivity analysis. Interpret statistical and business significance separately. No winner or conversion-rate result has been established.

See [effect size and power](../03-effect-size-and-power.md) for the conceptual foundation.