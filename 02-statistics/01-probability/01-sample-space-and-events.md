# Lesson 1 — Sample Space and Events

## Fundamentals

- Experiment: a process producing an outcome.
- Outcome: one possible result.
- Sample space (Ω): the set of all possible outcomes.
- Event (A): a subset of the sample space.
- Cardinality |A|: the number of elements in A.

For a six-sided die, Ω = {1,2,3,4,5,6}. The event of rolling an even number is A = {2,4,6}. Thus A ⊆ Ω and |A| = 3.

An elementary event contains one outcome; a compound event contains multiple outcomes. The impossible event is the empty set ∅; the certain event is Ω.

## Product application

For one AI-generated answer, assume feedback is classified into exactly one of positive, negative or no feedback. The sample space contains all three categories; the event of feedback being submitted contains positive and negative only.

## Fundamental counting principle

For two users who can convert (C) or not (N), assuming all combinations are possible:

Ω = {CC, CN, NC, NN}.

There are 2 × 2 = 4 outcomes. Exactly one conversion corresponds to {CN, NC}.

For n observations with k possible outcomes each, if all combinations are possible:

$$|\Omega|=k^n$$

Statistical independence is not required for this counting rule. Possible outcomes need not be equally probable.

## Python implementation

```python
from itertools import product

sample_space = set(product(["C", "N"], repeat=2))
event_A = {outcome for outcome in sample_space
           if outcome.count("C") == 1}

print(len(sample_space))  # 4
print(len(event_A))       # 2
```

## Interview practice

All questions below are simulated, not verified reports from company interviews.

### Level 1 — E-commerce funnel

A session can have no cart addition and no purchase, cart addition without purchase, or cart addition and purchase. Purchase without cart addition is impossible.

Define the sample space and the event of no purchase.

**Solution:** Ω = {(no cart, no purchase), (cart, no purchase), (cart, purchase)}. |Ω| = 3. A = {(no cart, no purchase), (cart, no purchase)}. |A| = 2. A is a subset because every outcome in A belongs to Ω.

### Level 2 — Subscription outcomes

Three users can subscribe (S) or remain free (F). Assume all combinations are possible.

- Ω = {SSS, SSF, SFS, SFF, FSS, FSF, FFS, FFF}
- |Ω| = 2³ = 8
- Exactly two subscribe: A = {SSF, SFS, FSS}; |A| = 3.
- At least two subscribe: B = {SSF, SFS, FSS, SSS}; |B| = 4.

### Follow-up exercise

Five users each have two possible outcomes (S or F). Find the sample space cardinality and the number of outcomes where exactly one user subscribes. Try counting without enumerating the full sample space.

## Learning checkpoint — 2026-12-06

- Lesson 1 theory introduced.
- Level 1 passed independently.
- Level 2 three-user solution reviewed.
- Five-user exercise: sample space cardinality correctly identified as 2⁵ = 32; exactly-one-subscriber count pending.
- Next concept: combinations as a counting shortcut.
- Levels 3 and 4 pending.
- Next lesson after mastery: fundamentals of probability.

## Content idea

Why defining possible outcomes is the first step in calculating probability.

## Checkpoint update — 2026-12-06

Permutations and combinations theory has now been covered in [the counting lesson](02-permutations-and-combinations.md). The exactly-one-subscriber follow-up remains unanswered independently. Proceed to fundamentals of probability next; revisit counting in applied probability questions. Levels 3 and 4 of the original assessment remain pending.

## Transition: why we need permutations and combinations

We can count the entire sample space for five binary user outcomes using 2⁵ = 32. But the event of exactly one subscriber requires counting only outcomes that meet a condition. Listing all 32 outcomes is unnecessary and becomes impractical as the number of users grows. The key is to distinguish selecting which users subscribe from arranging items in an order. This motivates permutations and combinations, which give us systematic counting shortcuts before we assign probabilities.

**Next:** [Permutations and combinations](02-permutations-and-combinations.md).
