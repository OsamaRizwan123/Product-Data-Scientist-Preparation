# Permutations and Combinations

## Where we left off

In [Sample Space and Events](01-sample-space-and-events.md), we counted 32 possible outcomes for five users who can subscribe or remain free. We then asked how to count outcomes with exactly one subscriber without listing all 32. Each such outcome is determined by the identity of the one subscriber. More generally, selecting which users subscribe is an unordered selection, whereas assigning distinct prompts to display positions is an ordered arrangement. These two counting problems motivate combinations and permutations respectively.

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

## Transition: from counting to probability

Counting tells us how many outcomes are possible and how many belong to an event, but not how likely those outcomes are. If all outcomes are equally likely, the ratio of favorable outcomes to total outcomes gives the event probability. When outcomes are not equally likely, we must account for their individual probabilities instead. The next lesson, Fundamentals of Probability, will establish these rules and explain when counting is sufficient. The independent-user subscription example will later connect combinations to the binomial distribution.
