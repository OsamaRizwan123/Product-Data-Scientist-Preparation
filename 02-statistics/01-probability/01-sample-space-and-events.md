# 01 — Sample Space and Events

Probability measures uncertainty. Before assigning probabilities, we must specify what can happen and which outcomes constitute the event of interest.

## 1. Fundamental concepts

| Concept | Definition | Die example |
|---|---|---|
| Experiment | A process producing an outcome | Roll a six-sided die |
| Outcome | One possible result | Roll a 4 |
| Sample space (Ω) | Set of all possible outcomes | {1,2,3,4,5,6} |
| Event (A) | A subset of the sample space | {2,4,6} |
| Cardinality | Number of elements in a set | \|Ω\| = 6, \|A\| = 3 |

An event occurs when the observed outcome belongs to it. The notation A ⊆ Ω means every outcome in A belongs to Ω.

An elementary event contains one outcome; a compound event contains multiple outcomes. The impossible event is ∅; the certain event is Ω.

A sample space should be exhaustive and its individual outcomes mutually exclusive at the chosen level of observation. It can be finite (die rolls), countably infinite (number of attempts until success), or uncountable (idealized continuous delivery time). Cardinality-based probability calculations discussed later apply only under appropriate finite, equally likely assumptions.

## 2. Product application: AI feedback

Suppose each generated answer is classified into exactly one feedback category: positive, negative, or no feedback.

Ω = {positive, negative, no feedback}.

A = {positive, negative} represents feedback submitted. |Ω| = 3 and |A| = 2. These counts do not imply that two-thirds of answers receive feedback: the categories need not be equally likely.

## 3. Counting outcomes

For two distinct users who can convert (C) or not (N), assuming all combinations are possible:

Ω = {CC, CN, NC, NN}.

There are 2 × 2 = 4 outcomes. Exactly one conversion corresponds to {CN, NC}. The positions identify users, so CN and NC are distinct outcomes.

For n observations with k possible outcomes each, when every combination is possible:

$$|\Omega|=k^n$$

This follows by multiplying the number of available choices at each position. Statistical independence is not required for counting; restrictions on possible combinations can change the count.

## 4. Worked example: three subscription users

Each user can subscribe (S) or remain free (F).

Ω = {SSS, SSF, SFS, SFF, FSS, FSF, FFS, FFF}.

- Total outcomes: 2³ = 8.
- Exactly two subscribe: A = {SSF, SFS, FSS}; |A| = 3.
- At least two subscribe: B = {SSF, SFS, FSS, SSS}; |B| = 4.

"Exactly" fixes the count; "at least" includes that count and every larger feasible count.

## 5. Worked example: five subscription users

Extend the same experiment to five distinct users. Each has two possible outcomes, and all combinations are possible.

$$|\Omega|=2^5=32$$

Instead of listing all 32 outcomes, consider the event E that exactly one user subscribes:

| Subscriber | Outcome |
|---|---|
| User 1 | SFFFF |
| User 2 | FSFFF |
| User 3 | FFSFF |
| User 4 | FFFSF |
| User 5 | FFFFS |

E contains five outcomes, so |E| = 5. Once the subscriber is selected, the remaining four positions must be F.

This shortcut works because we only need to identify which user subscribes. What if exactly two or three users subscribe? Listing outcomes becomes more cumbersome, motivating a general counting method.

## 6. Python implementation

```python
from itertools import product

sample_space = set(product(["S", "F"], repeat=5))
event = {outcome for outcome in sample_space
         if outcome.count("S") == 1}

print(len(sample_space))  # 32
print(len(event))         # 5
```

## 7. Interview practice

These are simulated questions, not verified company interview reports.

**Conceptual — E-commerce funnel:** A session can have no cart and no purchase, cart without purchase, or cart and purchase. Purchase without cart is impossible. Define the sample space and event of no purchase.

**Solution:** Ω = {(no cart, no purchase), (cart, no purchase), (cart, purchase)}. A contains the first two outcomes. |Ω| = 3 and |A| = 2.

**Mathematical:** The three-user and five-user worked examples above illustrate counting sample spaces and events.

**Applied:** A product team tracks clicks and purchases. If purchase without a tracked click is possible, should that outcome be excluded? No: the sample space must reflect the actual measurement process, including tracking limitations.

## 8. Transition to the next chapter

The five-user example shows that counting an event can be much easier than enumerating the sample space. To generalize this shortcut, we need to distinguish selecting items from arranging them in order. The next chapter introduces permutations and combinations, which will later help calculate probabilities such as the chance of exactly three subscriptions.

**Next:** [02 — Permutations and Combinations](02-permutations-and-combinations.md).
