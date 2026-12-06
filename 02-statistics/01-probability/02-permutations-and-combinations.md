# Permutations and Combinations

## Intuition
Permutations count ordered arrangements; combinations count unordered selections. Assume distinct items and selection without replacement.

## Mathematics
For r ordered positions from n items, there are n(n−1)…(n−r+1) choices.

$$P(n,r)=\frac{n!}{(n-r)!}$$

Each unordered group of r distinct items has r! arrangements, so dividing eliminates duplicate orderings:

$$\binom{n}{r}=\frac{n!}{r!(n-r)!}$$

For example, ABC, ACB, BAC, BCA, CAB and CBA represent six permutations but one combination.

## Product examples and simulated interview questions

- Select and display two of five search results in distinct positions: 5 × 4 = 20 permutations. Positions refer to display order, not quality.
- Display three of six suggested prompts without repetition: 6!/3! = 120 arrangements.
- Select three of six prompts without regard to order: 120/3! = 20 groups.
- Select four of ten product features for testing: 10!/(4!6!) = 210 groups.

## Learning checkpoint — 2026-12-06

- Correctly calculated 120 permutations independently.
- Correctly explained why ignoring order reduces the count, identifying all six arrangements of ABC as equivalent.
- Reviewed the worked solution for selecting four of ten features.
- Direct counting exercises are lower priority than applying counting to probability, experimentation and statistical inference for experienced product data science roles. This is a preparation judgment, not verified company-specific interview frequency.
- Pending application: count outcomes with exactly one subscriber among five users; count groups of exactly three subscribers among ten users.
- Future probability application: ten independent users each subscribe with probability 20%; find the probability exactly three subscribe. Solution deferred until the relevant probability concepts are taught.

All interview examples are simulated, not verified company interview reports.
