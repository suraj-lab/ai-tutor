---
topic: "Bayes' theorem: lesson worksheet"
lecture: "lectures/BUCI091H7/Sec 2_4_default.txt"
---
# Worksheet: Bayes, the pregnancy test

> [!question] The problem
> 10% of women who buy a pregnancy test are pregnant. If she is pregnant, the test is positive 96% of the time (negative 4%). If she isn't, it is positive 5% of the time (negative 95%). The test comes up positive. What is the probability she is really pregnant? (Slide 49.)

Revision: [[26 Bayes theorem and counting]]. Before you start, write your gut answer: ?

## Part 1 — Count 1,000 women (00:03:51–00:05:42)

| Step | Question | Your answer |
|---|---|---|
| 1 | How many of the 1,000 are pregnant? | ? |
| 2 | How many aren't? | ? |
| 3 | Of the pregnant ones, how many test positive? | ? |
| 4 | Of the non-pregnant ones, how many test positive? | ? |
| 5 | How many positives altogether? | ? |
| 6 | Of the positives, what share are pregnant? | ? |

## Part 2 — The same counts as a table (00:07:27)

| | Positive | Negative | Row total |
|---|---|---|---|
| Pregnant | ? | ? | ? |
| Not pregnant | ? | ? | ? |
| **Column total** | ? | ? | 1,000 |

## Part 3 — The formula (00:08:01–00:09:17)

$A$ = positive test, $B$ = pregnant.

| Symbol | Value |
|---|---|
| $P(B)$ | ? |
| $P(B')$ | ? |
| $P(A \mid B)$ | ? |
| $P(A \mid B')$ | ? |

$$P(B \mid A) = \frac{P(A \mid B)\,P(B)}{P(A \mid B)\,P(B) + P(A \mid B')\,P(B')} = \frac{?}{? + ?} = ?$$

Which number in Part 1 matches the top of the fraction (×1,000)? ? And the bottom? ?

Prior = ?  Posterior = ?

## Part 4 — Change the base rate (00:06:26–00:07:20)

| Pregnant out of 1,000 | True positives | False positives | $P(\text{pregnant} \mid +)$ |
|---|---|---|---|
| 500 | ? | ? | ? |
| 100 | 96 | 45 | 0.6809 |
| 10 | ? | ? | ? |

In one sentence, why does the answer fall as pregnancy gets rarer? ?

## Next

Counting: [[Worksheet counting]].
