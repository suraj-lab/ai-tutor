---
topic: Analytical Foundations of Data Science (BUCI091H7), Statistics 2.4, Bayes' theorem, prior and posterior, base rates, the counting rule, factorials, permutations and combinations
lecture: "lectures/BUCI091H7/Sec 2_4_default.txt"
status: notes written, not yet taught or practised
---
# Bayes' theorem and counting

**The question:** a test is right 96% of the time when someone is pregnant. The test comes back positive. What is the chance she really is pregnant? (It isn't 96%.)
**The answer:** you know $P(\text{positive} \mid \text{pregnant})$, but you want $P(\text{pregnant} \mid \text{positive})$. Bayes' theorem turns one into the other, and it needs one extra number: how common pregnancy was *before* the test (the prior, or base rate). With a 10% base rate the answer is 0.68.

> [!tip] The one idea
> **Imagine 1,000 people and count.** Split them by the truth (pregnant or not), then split each group by the test result. A positive result puts you in one of two groups, the true positives and the false positives. The answer is "true positives ÷ all positives". Bayes' formula is this count written with probabilities.

Video length 20:49. Timestamps are `hh:mm:ss` in `Sec 2_4_default.txt`. Slides 47–63 were read from video frames. Previous note: [[25 Contingency tables and tree diagrams]].

> [!note] Not from the lecture
> The number checks, the 1% and 50% versions of the pregnancy example, and the practice questions are mine (checked in Python).

## Part 1 — Bayes' formula, and where it comes from (00:00:03–00:01:55)

Slide 47: a theorem "published by Thomas Bayes (1702–1761)" that "provides a method of revising probabilities to reflect new information". A **prior** (unconditional) probability of $B$ "is revised after event $A$ has occurred to yield a **posterior** (conditional) probability".

$$P(B \mid A) = \frac{P(A \mid B)\,P(B)}{P(A)}$$

It's "a fundamental formula [for updating] beliefs … with new evidence" (00:00:22). The lecturer derives it in three steps from the multiplication law ([[24 Rules of probability]], Part 7):

| Step | What you do | Result |
|---|---|---|
| 1 | Write the multiplication law | $P(A \cap B) = P(A \mid B)\,P(B)$ |
| 2 | Swap the letters $A$ and $B$ | $P(B \cap A) = P(B \mid A)\,P(A)$ |
| 3 | "$A$ and $B$" is the same event as "$B$ and $A$", so the right-hand sides are equal | $P(B \mid A)\,P(A) = P(A \mid B)\,P(B)$ |
| 4 | Divide both sides by $P(A)$ | $P(B \mid A) = \dfrac{P(A \mid B)\,P(B)}{P(A)}$ |

> "It's not difficult to get to, but it's an extremely powerful idea." (00:01:50)

Think of step 3 as a balance, as with an equation: two expressions for the same weight, so set them equal. Step 4 does the same thing to both sides.

## Part 2 — The expanded form (00:01:55–00:02:30)

Often $P(A)$ isn't given (slide 48). $A$ happens either together with $B$ or together with $B'$, so

$$P(A) = P(A \mid B)\,P(B) + P(A \mid B')\,P(B')$$

which gives "the most useful and common form of Bayes' Theorem":

$$P(B \mid A) = \frac{P(A \mid B)\,P(B)}{P(A \mid B)\,P(B) + P(A \mid B')\,P(B')}$$

**Reading it:** the top is one path through a tree (B, then A). The bottom is *every* path that ends in A. So: "the paths to A that went through B, out of all the paths to A".

## Part 3 — The pregnancy test by counting (00:02:30–00:06:26)

Slide 49:

> Suppose that 10 percent of the women who purchase over-the-counter pregnancy testing kits are actually pregnant. For a particular brand of kit, if a woman is pregnant, the test will yield a positive result 96 percent of the time and a negative result 4 percent of the time (called a "false negative"). If she is not pregnant, the test will yield a positive result 5 percent of the time (called a "false positive") and a negative result 95 percent of the time. Suppose the test comes up positive. What is the probability that she is really pregnant?

| Term | Plain meaning | Here |
|---|---|---|
| False negative | the test says "no" but the answer is "yes" | 4% of pregnant women |
| False positive | the test says "yes" but the answer is "no" | 5% of non-pregnant women |

"we're going to do this in a more brute force way. So let's assume there's a thousand women" (00:03:51). Slide 50 draws the tree:

```mermaid
flowchart LR
    W(("1,000 women")) -- "10%" --> P["100 pregnant"]
    W -- "90%" --> N["900 not pregnant"]
    P -- "96%" --> PP["96 test positive ✓"]
    P -- "4%" --> PN["4 test negative (false negative)"]
    N -- "5%" --> NP["45 test positive (false positive)"]
    N -- "95%" --> NN["855 test negative ✓"]
```

One operation at a time:

| Step | Question | Calculation | Count |
|---|---|---|---|
| 1 | How many are pregnant? | $0.10 \times 1000$ | 100 |
| 2 | How many aren't? | $1000 - 100$ | 900 |
| 3 | Pregnant and positive? | $0.96 \times 100$ | 96 |
| 4 | Not pregnant but positive? | $0.05 \times 900$ | 45 |
| 5 | All positives | $96 + 45$ | 141 |
| 6 | Of the positives, how many are pregnant? | $96 / 141$ | $0.6809$ |

So a positive test means "roughly just over two thirds" (00:05:32), not 96%. The belief has gone from 0.1 to 0.68: "it has substantially increased, but it still isn't anywhere near" the test's 96% and 95% accuracy figures (00:05:59).

## Part 4 — Why: the base rate (00:06:26–00:07:20)

> "because [most] people aren't pregnant, they're going to start dominating. Even though there's far fewer false positives, they start to dominate the whole of the proportion of people who … test positive." (00:06:30)

5% of a big group (900) is 45 people, which is almost half the size of 96% of a small group (100). The **base rate** is how common the condition is before any test. The lecturer compares three base rates, two of them in words only (00:06:49); here they are with numbers:

| Pregnant out of 1,000 | True positives ($0.96 \times$) | False positives ($0.05 \times$) | $P(\text{pregnant} \mid +)$ |
|---|---|---|---|
| 500 | 480 | 25 | $480/505 = 0.9505$ |
| 100 (the slide) | 96 | 45 | $96/141 = 0.6809$ |
| 10 | 9.6 | 49.5 | $9.6/59.1 = 0.1624$ |

With 500 and 500 "you'll get back to these original proportions equivalent to the accuracies". With 10 pregnant, "the false positives will absolutely dominate". So "the base rate needs to be taken [into] account whenever you do any of these tests" (00:07:10).

## Part 5 — The same answer from the formula (00:07:20–00:09:17)

Slide 51 puts the counts in a contingency table ([[25 Contingency tables and tree diagrams]]):

| | Positive test | Negative test | Row total |
|---|---|---|---|
| Pregnant | 96 | 4 | 100 |
| Not pregnant | 45 | 855 | 900 |
| **Column total** | 141 | 859 | **1,000** |

Events: $A$ = positive test, $A'$ = negative test, $B$ = pregnant, $B'$ = not pregnant. The facts:

| Given fact | Value | Its complement |
|---|---|---|
| $P(B)$ | 0.10 | $P(B') = 0.90$ |
| $P(A \mid B)$ | 0.96 | $P(A' \mid B) = 0.04$ |
| $P(A \mid B')$ | 0.05 | $P(A' \mid B') = 0.95$ |

Slide 52, plugging in:

$$P(B \mid A) = \frac{0.96 \times 0.1}{0.96 \times 0.1 + 0.05 \times 0.9} = \frac{0.096}{0.141} = 0.6809$$

"it's exactly the same as the technique we've just done" (00:08:18). The top, 0.096, is the 96 women out of 1,000. The bottom, 0.141, is the 141 positives out of 1,000.

| Name | Meaning | Value |
|---|---|---|
| **Prior** | belief before the test, $P(B)$ | 0.10 |
| **Posterior** | belief after a positive result, $P(B \mid A)$ | 0.6809 |

> "this really is the only formal way to improve your belief." (00:09:04)

## Part 6 — More than two categories (00:09:17–00:10:26)

Slide 53: $B$ can have "as many mutually exclusive and collectively exhaustive categories as we wish ($B_1, B_2, \dots, B_n$)":

$$P(B_i \mid A) = \frac{P(A \mid B_i)\,P(B_i)}{P(A \mid B_1)\,P(B_1) + P(A \mid B_2)\,P(B_2) + \dots + P(A \mid B_n)\,P(B_n)}$$

The bottom is the same for every $i$; only the top changes.

## Part 7 — Three hospitals (00:10:26–00:14:37)

Slide 54:

> Based on historical data, three hospital trauma centers have 50, 30, and 20 percent of the cases, respectively. The probability of a case resulting in a malpractice suit in each of the three hospitals is .001, .005, and .008, respectively. If a malpractice suit is filed, what is the probability that it originated in hospital 1?

Events: $A$ = a malpractice suit is filed. $B_i$ = the patient was treated at trauma centre $i$.

The worksheet layout of slide 57, one column at a time:

| Hospital | Prior $P(B_i)$ | Given $P(A \mid B_i)$ | Joint $P(A \mid B_i)\,P(B_i)$ | Posterior $P(B_i \mid A)$ |
|---|---|---|---|---|
| 1 | 0.50 | 0.001 | $0.001 \times 0.50 = 0.0005$ | $0.0005 / 0.0036 = 0.1389$ |
| 2 | 0.30 | 0.005 | $0.005 \times 0.30 = 0.0015$ | $0.0015 / 0.0036 = 0.4167$ |
| 3 | 0.20 | 0.008 | $0.008 \times 0.20 = 0.0016$ | $0.0016 / 0.0036 = 0.4444$ |
| **Total** | 1.00 | | $P(A) = 0.0036$ | 1.0000 |

**Check:** the posteriors add up to 1: $0.1389 + 0.4167 + 0.4444 = 1.0000$ ✓ ("this should add up to one", 00:12:28).

**What it says** (slide 55): "Although hospital 1 sees 50 percent of the trauma patients, it is expected to generate less than half the malpractice suits because the other two hospitals have a much higher incidence of malpractice suits." Per case, hospital 1's suit rate (0.001) is 5 times lower than hospital 2's and 8 times lower than hospital 3's (00:12:00).

"once you've got the denominator … it's very easy just to plug in" the others (00:12:14).

**As areas** (slide 58). The box is all patients, split 50 : 30 : 20 by hospital. Inside each strip is a thin sliver for "suit filed". Given a suit, only the slivers matter, and the posterior is each sliver's share of the total sliver area:

```mermaid
flowchart LR
    All["All cases (area 1)<br/>H1 0.50 | H2 0.30 | H3 0.20"] -- "suit filed" --> Slivers["slivers: 0.0005 + 0.0015 + 0.0016 = 0.0036"]
    Slivers --> Post["shares of the slivers:<br/>H1 13.89%, H2 41.67%, H3 44.44%"]
```

> "intuitions don't really help in these cases unless you've really thought these through … going back to the original tree version and convincing yourself this is correct is the underpinning of understanding of Bayes Theorem." (00:14:19)

## Part 8 — The fundamental rule of counting (00:14:37–00:17:00)

To get a classical probability ([[23 Probability basics]], Part 8) you need to count outcomes, and "often there's a combinatorial part to it" (00:14:54).

Slide 59: "If event A can occur in $n_1$ ways and event B can occur in $n_2$ ways, then events A and B can occur in $n_1 \times n_2$ ways." For $m$ events: $n_1 \times n_2 \times \dots \times n_m$.

**Worked example, slides 59–60:** stock-keeping unit (SKU) labels like AF1078, two letters then four digits.

| Box | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| What goes in it | letter | letter | digit | digit | digit | digit |
| Choices | 26 | 26 | 10 | 10 | 10 | 10 |

$$26 \times 26 \times 10 \times 10 \times 10 \times 10 = 6{,}760{,}000$$

"Such a system should suffice for a moderately large retail store" (slide 60). Another digit multiplies by 10 (67.6 million); another letter by 26 (00:16:36).

> [!warning] Audio slip
> The transcript says "two letters and three four digits" (00:16:03). The slide has four digits, which is what gives 6,760,000.

## Part 9 — Factorials (00:17:00–00:18:46)

Slide 61: "The number of unique ways that $n$ items can be arranged in a particular order is $n$ **factorial**":

$$n! = n \times (n-1) \times (n-2) \times \dots \times 1$$

| $n$ | $n!$ | Check |
|---|---|---|
| 3 | $3 \times 2 \times 1 = 6$ | |
| 4 | $4 \times 3 \times 2 \times 1 = 24$ | $= 4 \times 3!$ $= 4 \times 6$ |
| 5 | $120$ | $= 5 \times 24$ |

"70 factorial … would be too big to fit on" a standard calculator (00:17:27).

**Why it's a product** (the counting rule again). A service truck must make three stops A, B, C: 3 choices for the first stop, then 2 left, then 1, so $3 \times 2 \times 1 = 6$. Listed (00:18:16):

| Start with A | Start with B | Start with C |
|---|---|---|
| ABC, ACB | BAC, BCA | CAB, CBA |

## Part 10 — Permutations and combinations (00:18:46–00:20:48)

Slide 62:

| | Plain meaning | Formula |
|---|---|---|
| **Permutation** | choose $r$ of $n$ items, and the **order matters** | $_nP_r = \dfrac{n!}{(n-r)!}$ |
| **Combination** | choose $r$ of $n$ items "without replacement", **order doesn't matter** | $_nC_r = \dfrac{n!}{r!\,(n-r)!}$ |

**Worked example, slide 63.** Five customers A–E need service calls, but the technician can only do three before noon.

*Permutation: the order matters* (to the customers).

$$_5P_3 = \frac{5!}{(5-3)!} = \frac{5 \cdot 4 \cdot 3 \cdot 2 \cdot 1}{2!} = \frac{120}{2} = 60$$

Check with the counting rule: $5 \times 4 \times 3 = 60$ (5 choices for the first call, 4 for the second, 3 for the third). ✓

*Combination: "The customers don't care when they are serviced as long as it's before noon."*

$$_5C_3 = \frac{5!}{3!\,(5-3)!} = \frac{120}{(3 \cdot 2 \cdot 1)(2 \cdot 1)} = \frac{120}{12} = 10$$

**Why divide by $3!$?** Each group of three, e.g. {A, B, C}, appears in the 60 permutations $3! = 6$ times (ABC, ACB, BAC, BCA, CAB, CBA). If order doesn't matter, those 6 are one choice: $60 / 6 = 10$. "if we selected, for example, ABC, BCA and CBA … [they're] all the same" (00:20:30).

> [!warning] Audio slip
> At 00:19:18 the lecturer says "If you don't care about the ordering of them, you multiply by the number of items". It's *divide* by $r!$, as the slide and his own example (00:20:08, "we can divide that by three factorial") show.

## Common slips

> [!warning] Common slips
> - **Reading the test's accuracy as the answer.** $P(+ \mid \text{pregnant}) = 0.96$ isn't $P(\text{pregnant} \mid +) = 0.68$. Ask which event is known.
> - **Ignoring the base rate.** A rare condition means most positives can be false positives.
> - **Leaving out the false-positive path in the denominator.** The bottom adds up *every* way to get a positive.
> - **Posteriors that don't add up to 1.** With $n$ categories, the posteriors must add up to 1; if not, the denominator is wrong.
> - **Permutation or combination?** Ask: would swapping two chosen items give a different answer? Yes → permutation. No → combination (divide by $r!$).
> - **$(n - r)!$ isn't $n! - r!$.** $5!/(5-3)! = 120/2$, not $120/(120 - 6)$.

## Practice

Try first, then click to reveal.

1. **Recall:** put the derivation of Bayes' formula in order: (a) divide by $P(A)$; (b) write $P(A \cap B) = P(A \mid B)P(B)$; (c) set the two right-hand sides equal; (d) swap $A$ and $B$.

> [!success]- Answer
> b, d, c, a.

2. **Recall:** in the pregnancy example, which number is the prior and which the posterior?

> [!success]- Answer
> Prior $P(\text{pregnant}) = 0.10$ (before the test). Posterior $P(\text{pregnant} \mid \text{positive}) = 0.6809$ (after a positive result).

3. **Compute (counting):** in the 1,000-women tree, how many test *negative*, and of those, what share are actually pregnant?

> [!success]- Answer
> Negatives: $4 + 855 = 859$. Pregnant among them: $4/859 = 0.0047$. A negative result is very reliable here.

4. **Compute:** redo the pregnancy example with 20 pregnant out of 1,000 (same 96% and 5%).

> [!success]- Answer
> True positives $0.96 \times 20 = 19.2$; false positives $0.05 \times 980 = 49$; total 68.2. $P = 19.2/68.2 = 0.2815$.

5. **Explain why:** why does a test that is "95% accurate" give a posterior far below 95% when the condition is rare?

> [!success]- Answer
> The false-positive rate applies to the large healthy group, so it produces many false positives, enough to outnumber the true positives from the small group that has the condition. That's the base rate effect.

6. **Compute:** a disease affects 2% of people. The test detects it 90% of the time, and gives a false positive 10% of the time. $P(\text{disease} \mid +)$?

> [!success]- Answer
> $\dfrac{0.9 \times 0.02}{0.9 \times 0.02 + 0.1 \times 0.98} = \dfrac{0.018}{0.116} = 0.1552$.

7. **Compute:** in the hospital example, find $P(B_2 \mid A)$ from scratch.

> [!success]- Answer
> $\dfrac{0.005 \times 0.30}{0.0005 + 0.0015 + 0.0016} = \dfrac{0.0015}{0.0036} = 0.4167$.

8. **Spot the slip:** "Hospital 1 sees half the patients, so half of all malpractice suits come from hospital 1."

> [!success]- Answer
> That uses only the prior. Hospital 1's suit rate per case is much lower, so its posterior is $0.1389$, about 14% of suits.

9. **Compute (counting):** how many licence codes have three letters followed by three digits?

> [!success]- Answer
> $26^3 \times 10^3 = 17{,}576 \times 1{,}000 = 17{,}576{,}000$.

10. **Compute:** $4!$ and $5!$. List all orders of the two stops X and Y, and say which factorial counts them.

> [!success]- Answer
> $4! = 24$, $5! = 120$. XY and YX: $2! = 2$.

11. **Permutation or combination?** (a) choose a chair and a secretary from 6 people; (b) choose a 2-person committee from 6 people. Compute both.

> [!success]- Answer
> (a) order matters (the roles differ): $_6P_2 = 6!/4! = 6 \times 5 = 30$. (b) order doesn't matter: $_6C_2 = 30 / 2! = 15$.

12. **Spot the slip:** "For combinations, multiply the permutation count by $r!$ because there are more ways when order doesn't matter."

> [!success]- Answer
> Backwards: ignoring order merges groups, so there are *fewer* choices. Divide by $r!$: $_5C_3 = 60/6 = 10$.

13. **Exam-style:** 1% of transactions are fraud. A detector flags 99% of frauds and 2% of legitimate transactions. A transaction is flagged. Draw the 10,000-transaction tree and find $P(\text{fraud} \mid \text{flagged})$.

> [!success]- Answer
> 100 fraud → 99 flagged; 9,900 legitimate → 198 flagged. $P = 99 / (99 + 198) = 99/297 = 0.3333$. Two in three flags are false alarms.

## Next

Back to [[00 Progress]]. Lesson plan for all four lectures: [[27 Probability teaching prep]]. Next: [[28 Discrete distributions]], then [[29 Continuous distributions]] and [[30 Sampling and estimation]]; hypothesis testing and regression follow in [[31 Hypothesis testing concepts]] to [[33 Correlation test and simple regression]].
