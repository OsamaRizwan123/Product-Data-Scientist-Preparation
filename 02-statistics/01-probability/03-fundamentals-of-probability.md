# 03 — Fundamentals of Probability

**Previous:** [Permutations and Combinations](02-permutations-and-combinations.md)

Counting possible outcomes does not tell us how likely they are. This chapter introduces probability rules and shows how they translate into unique-user engagement and feature-overlap analysis.

## Before we start: what are we actually trying to calculate?

Imagine you work at a streaming company. Your manager asks how many users watch movies or series. You have two dashboard numbers: 60% watch movies and 50% watch series. Adding them gives 110%. That cannot represent the percentage of unique users. But neither dashboard number is necessarily wrong. The same person can appear in both groups.

This chapter will show you how to solve that problem, starting with the basic rules of probability. You do not need to memorize a complicated formula before understanding the problem.

## 1. Probability axioms

For a sample space Ω and events A, B:

- Non-negativity: $P(A)\geq 0$.
- Normalization: $P(\Omega)=1$.
- Countable additivity: for pairwise disjoint events, the probability of their union equals the sum of their probabilities. For two disjoint events, $P(A\cup B)=P(A)+P(B)$.

Think of axioms as the starting rules of the mathematical system. Non-negativity means an event cannot have a negative chance. Normalization means something in the sample space must happen. Additivity means we can combine separate groups without worrying about duplicates, provided they genuinely do not overlap.

For example, imagine 100 accounts. If every account belongs to exactly one subscription tier, counting the 25 Plus accounts and 5 Pro accounts gives 30 different paid accounts. No account is counted twice. But if the categories were "uses text" and "uses voice", the same account could belong to both. We would need a different calculation.

These imply $P(\varnothing)=0$ and $0\leq P(A)\leq 1$. For example, if 70% of accounts are free, 25% Plus and 5% Pro, and the categories are mutually exclusive and exhaustive, the paid-account probability is 30%.

## 2. Classical versus empirical probability

For a finite sample space with equally likely outcomes,

$$P(A)=\frac{|A|}{|\Omega|}.$$

This follows because normalization and additivity assign probability 1/N to each of N equally likely outcomes. A fair die has three even outcomes among six, giving 3/6 = 0.5.

Why divide by six in the die example? Imagine each face has the same unknown probability q. Since one of the six faces must occur, 6q = 1, so q = 1/6. The even event contains faces 2, 4 and 6. They cannot occur simultaneously on a single roll, so we add their probabilities: 1/6 + 1/6 + 1/6 = 3/6.

Equal likelihood is essential. A user either converts or does not, but this does not imply a 50% conversion probability.

If 500 of 10,000 observed users convert, the empirical proportion is 5%. For a uniformly randomly selected user from this observed population, the probability of having converted is exactly 5%. For future users or a broader population, this is an estimate, not a guaranteed probability.

Descriptive analytics and probability can use identical arithmetic but different interpretations. With complete user-level data, a company can directly count distinct users. Probability rules are especially helpful when only aggregate counts or rates are available, or when reasoning about uncertain outcomes.

## 3. Event operations

| Operation | Meaning |
|---|---|
| Union A ∪ B | A or B or both |
| Intersection A ∩ B | Both A and B |
| Complement Aᶜ | A does not occur |
| Disjoint events | No shared outcomes |

Disjointness is not the same as independence. Independence will be developed in a later chapter.

### Read the symbols as ordinary language

The union symbol means OR, including the possibility that both conditions hold. The intersection symbol means AND. If a user watches both Reels and Stories, they satisfy the union as well as the intersection. "Exactly one" is different: it excludes users who do both.

## 4. General addition rule

$$P(A\cup B)=P(A)+P(B)-P(A\cap B).$$

Adding individual events counts shared outcomes twice; subtracting the intersection counts them once. Formally, partition the union into three disjoint regions: A only, B only and both. Additivity over these regions yields the formula.

Imagine ten users. Users 1 through 6 watch Reels, and users 5 through 9 view Stories. Write the two groups on paper. Users 5 and 6 appear in both lists. Adding six and five gives eleven entries, but there are only nine different people. Remove the two duplicate entries and you get nine. Dividing by ten gives 90%.

This is why the subtraction is necessary. We are not removing the overlapping people from the population; we are removing their extra copies from the count.

Example: 80% of Instagram users watch Reels, 45% view Stories and 35% do both. Unique engagement is 80 + 45 − 35 = 90%.

A claim that 60% watch movies and 50% watch series implies 110% unique engagement is invalid. The underlying mistake is assuming disjointness; the overlap must be accounted for. The sum of individual rates can exceed 100%, but a union probability cannot.

## 5. Complement rule

A and its complement are disjoint and together exhaust the sample space. Thus

$$P(A)+P(A^c)=P(\Omega)=1,$$

$$P(A^c)=1-P(A).$$

Example: 92% of chatbot requests receive a correct response, 6% an incorrect response and 2% no response. The probability of not receiving a correct response is 8%, regardless of whether no response is classified as incorrect. Incorrect responses per request are 6%, coverage is 98%, and accuracy among answered requests is 92/98 ≈ 93.88%. Define the denominator and outcome carefully.

For two features, neither is the complement of their union:

$$P((A\cup B)^c)=1-P(A\cup B).$$

Example: food adoption 65%, grocery adoption 40%, both 25%. At least one = 80%; neither = 20%.

### Worked example: reconstructing overlap

Suppose 75% of Spotify users listen to music, 35% listen to podcasts and 10% listen to neither. At least one = 90%. Adding the two rates gives 110%, so the 20 percentage-point excess is the overlap.

$$P(M\cap P)=0.75+0.35-(1-0.10)=0.20.$$

| Exclusive segment | Share |
|---|---:|
| Music only | 55% |
| Podcasts only | 15% |
| Both | 20% |
| Neither | 10% |
| Total | 100% |

## 6. Inclusion–exclusion for three events

$$
\begin{aligned}
P(A\cup B\cup C)={}&P(A)+P(B)+P(C)\\
&-P(A\cap B)-P(A\cap C)-P(B\cap C)\\
&+P(A\cap B\cap C).
\end{aligned}
$$

### Why can't we simply repeat the two-event subtraction?

With two features, adding both groups counts a shared user twice. Subtracting the shared group once leaves that user counted once. With three features, there are three pairs to subtract, and a user who belongs to all three belongs to every one of those pairs. This creates a new problem.

### Why add the triple intersection?

Imagine one user who uses text, image and voice. Adding the three individual rates counts that user three times. The user also satisfies each of the three pairwise AND conditions, so subtracting the pairwise intersections removes the user three times. The count is now zero. Adding the triple intersection restores the user once.

| Features used | Initially added | Pairwise subtractions | Triple addition | Final count |
|---|---:|---:|---:|---:|
| Exactly one | 1 | 0 | 0 | 1 |
| Exactly two | 2 | 1 | 0 | 1 |
| All three | 3 | 3 | 1 | 1 |
| None | 0 | 0 | 0 | 0 |

Every qualifying outcome is counted exactly once. Pairwise intersections include users who also belong to the third event.

### Derivation using the two-event rule

Read this section slowly. The counting explanation above is enough to apply the formula; the derivation explains why it follows from the rule we already know. We are not introducing a new rule in the first line.

Imagine putting the text and image user lists together into one deduplicated list called D. Now there are just two lists to compare: D and the voice list C. The original two-event rule applies to any two events, even when one event was constructed by combining other events.

Define D = A ∪ B. D is itself an event, so the familiar two-event rule gives

$$P(D\cup C)=P(D)+P(C)-P(D\cap C).$$

Replace D by A ∪ B. The overlap between D and C consists of outcomes belonging to A and C, or B and C:

$$(A\cup B)\cap C=(A\cap C)\cup(B\cap C).$$

Apply the two-event rule to these two intersections:

$$P(D\cap C)=P(A\cap C)+P(B\cap C)-P(A\cap B\cap C).$$

Substituting this and the expression for P(D) gives the three-event formula above. The final positive term arises because a negative intersection expression is itself subtracted.

For more events, the general pattern alternates: add individual probabilities, subtract pairwise intersections, add triple intersections, subtract four-way intersections, and continue.

## 7. Worked product example: ChatGPT feature adoption

All figures in this chapter are hypothetical.

| Metric | Share |
|---|---:|
| Text (A) | 80% |
| Image (B) | 40% |
| Voice (C) | 30% |
| A and B | 35% |
| A and C | 25% |
| B and C | 20% |
| All three | 15% |

Unique adoption = 80 + 40 + 30 − 35 − 25 − 20 + 15 = 85%.

To reconstruct exclusive regions, start with the triple overlap. Subtract it from each pairwise intersection. Then subtract the exclusive pairwise regions and triple region from each individual feature total.

| Exclusive segment | Calculation (percentage points) | Share |
|---|---|---:|
| Text only | 80 − 35 − 25 + 15 | 35% |
| Image only | 40 − 35 − 20 + 15 | 0% |
| Voice only | 30 − 25 − 20 + 15 | 0% |
| Text and image only | 35 − 15 | 20% |
| Text and voice only | 25 − 15 | 10% |
| Image and voice only | 20 − 15 | 5% |
| All three | Given | 15% |
| None | 100 − 85 | 15% |
| Total | | 100% |

Validate that all exclusive regions are nonnegative and sum to 100%. Also reconcile each original marginal and intersection. For text, 35 + 20 + 10 + 15 = 80%; image, 0 + 20 + 5 + 15 = 40%; voice, 0 + 10 + 5 + 15 = 30%.

All metrics must use the same eligible population, observation window and unit of analysis. Rounded percentages may cause small reconciliation differences. Negative exclusive regions beyond rounding indicate inconsistent inputs.

### How to calculate the text-only region without memorizing another formula

Start with the 80 text users out of 100. Of those, 35 also use image and 25 also use voice. Subtract both groups: 80 − 35 − 25 = 20. But the 15 users who use all three were included in both subtractions. We removed them twice when we only needed to remove them once. Add 15 back to obtain 35 text-only users. Check: 35 text-only + 20 text/image-only + 10 text/voice-only + 15 all-three = 80.

## 8. Python: aggregate versus user-level calculation

~~~python
from itertools import combinations

# Synthetic user IDs reproduce the worked example exactly.
A = set(range(80))
B = set(range(35, 55)) | set(range(65, 80)) | set(range(80, 85))
C = set(range(55, 65)) | set(range(65, 80)) | set(range(80, 85))
population = set(range(100))
events = [A, B, C]

direct = len(A | B | C)
inclusion_exclusion = sum(
    (-1)**(k+1) * sum(len(set.intersection(*group))
                      for group in combinations(events, k))
    for k in range(1, 4)
)
assert direct == inclusion_exclusion == 85
assert len(population - (A | B | C)) == 15
print(direct / len(population))  # 0.85
~~~

What is this code doing? Each set contains unique user IDs. The vertical bar between sets creates their union; set.intersection finds shared IDs. The direct calculation counts the union once. The second calculation loops over groups of one, two and three features, alternating positive and negative signs. Both approaches must agree because they count the same people. The population includes users with no feature activity, so the denominator is 100 rather than the number of engaged users.

When raw data is available, a SQL COUNT(DISTINCT user_id) over qualifying activity, divided by the eligible population, is often simpler. Use inclusion–exclusion when reconstructing unique reach from aggregate metrics. Overlap analysis can identify cross-feature adoption opportunities, but cannot by itself establish causal effects on retention.

## 9. Interview practice with solutions

These are simulated interview questions, not verified company interview reports.

### Level 1 — Conceptual: Instagram

Reels adoption is 70%, Stories 50%, Feed 40%. A manager claims 160% unique engagement. Explain the error and what additional data is needed.

**Solution:** The activities overlap. Adding marginal rates counts multi-feature users multiple times. Obtain all three inclusive pairwise intersections and the triple intersection, then apply inclusion–exclusion. Alternatively, directly count distinct engaged users from user-level data.

### Level 2 — Mathematical: Netflix

Among 100,000 users, movies 65%, series 55%, documentaries 30%, movies and series 35%, movies and documentaries 20%, series and documentaries 15%, all three 10%. Find the number using at least one, none, and exactly two.

**Solution:** At least one = 65 + 55 + 30 − 35 − 20 − 15 + 10 = 90%, or 90,000. None = 10%, or 10,000. Exactly two = (35 − 10) + (20 − 10) + (15 − 10) = 40%, or 40,000. Each inclusive pair contains the triple group, so subtract it once from each pair.

### Level 3 — Applied: Spotify

Music 75%, podcasts 35%, neither 10%. Find the overlap and propose a product action.

**Solution:** Union = 90%; overlap = 75 + 35 − 90 = 20%. Music-only users represent 55%. A randomized experiment could test whether podcast recommendations increase podcast adoption among that segment, with relevant engagement guardrails.

### Level 4 — Advanced: incomplete or inconsistent aggregates

Two features have adoption rates 80% and 45%. A dashboard reports 10% overlap. Is this possible?

**Solution:** No. Their implied union is 115%. Since the union cannot exceed 100%, overlap must be at least 25%. It cannot exceed the smaller marginal, 45%. Without the exact overlap, unique adoption can range from 80% to 100%. Check population definitions, time windows, duplicate identities and tracking quality before interpreting the dashboard.

## 10. Check your understanding before moving on

Try answering these without looking at the formulas above.

1. If 40% use A and 30% use B, can you conclude that 70% use at least one? Why?
2. If a user uses all three features, how many times do they appear in the three pairwise intersections?
3. If 10% use neither of two features, what is the union?
4. Why does a company with complete user-level data not need to reconstruct the union from aggregate rates?

Answers: (1) No, unless the events are disjoint. (2) Three times. (3) 90%. (4) It can count distinct eligible users directly; inclusion–exclusion is an alternative when only aggregate rates are available.

## 11. Key takeaways and next steps

Probability describes events on a defined sample space. Observed proportions can be interpreted as probabilities for uniformly sampled members of that population. Addition, complement and inclusion–exclusion rules do not require independence. They correct overlap, not causal bias.

The next topic is conditional probability and the multiplication rule, which address how the likelihood of one event changes when another event is known to have occurred.
