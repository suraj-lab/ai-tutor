---
topic: Analytical Foundations of Data Science (BUCI091H7), Statistics 2.2, complement, union and intersection, addition and multiplication laws, conditional probability, odds, independence
lecture: "lectures/BUCI091H7/Sec 2_2_default.txt"
status: notes written, not yet taught or practised
---
# Rules of probability

**The question:** once we have the probabilities of single events, how do we get the probability of "not A", "A or B", "A and B", and "A, given that we know B happened"?
**The answer:** four rules. *Not*: subtract from 1. *Or*: add, then take off the overlap you counted twice. *Given*: shrink the whole to $B$ and ask what share of it is also $A$. *And*: multiply $P(A \mid B)$ by $P(B)$. If knowing $B$ changes nothing, the events are **independent** and "and" is a plain product.

> [!tip] The one idea
> **"Given B" means B becomes the new whole.** Everything outside $B$ is ruled out, so you measure $A$ only inside $B$: "of the $B$ cases, what share are also $A$?" That single picture gives the conditional formula, the multiplication law and, in [[26 Bayes theorem and counting]], Bayes' theorem.

Video length 21:32. Timestamps are `hh:mm:ss` in `Sec 2_2_default.txt`. Slides 18–38 were read from video frames. "Property" in the transcript is "probability"; quotes are fixed in [brackets]. Previous note: [[23 Probability basics]]. Next: [[25 Contingency tables and tree diagrams]].

> [!note] Not from the lecture
> The 2 × 2 card table, the number checks and the practice questions are mine.

## Part 1 — The complement, "not A" (00:00:41–00:02:09)

The box is the whole sample space; the circle $A$ is the outcomes in the event. The **complement** $A'$ is "everything in the sample space $S$ except event $A$" (slide 18).

Die example (00:01:23): $A$ = "roll a 1" $= \{1\}$, so $A' = \{2, 3, 4, 5, 6\}$.

Between them $A$ and $A'$ cover everything, and one of them must happen, so

$$P(A) + P(A') = 1 \qquad\text{or}\qquad P(A') = 1 - P(A)$$

Check with the die: $P(A) = 1/6$, so $P(A') = 1 - 1/6 = 5/6$, and there are 5 outcomes in $A'$, each $1/6$. ✓

## Part 2 — Union and intersection, "or" and "and" (00:02:09–00:03:07)

Slide 19:

| Name | Symbol | Read as | Plain meaning |
|---|---|---|---|
| Union | $A \cup B$ | "$A$ or $B$" | outcomes in $A$, in $B$, or in both |
| Intersection | $A \cap B$ | "$A$ and $B$" | outcomes in both $A$ and $B$, the overlap only |

$P(A \cap B)$ is called the **joint probability** (slide 19).

> [!note] Not from the lecture
> "Or" here includes "both", the same as logical OR $\vee$ in [[11 Logic]], not exclusive or. $\cup$ looks like a cup and $\cap$ like a cap; $\cup$ matches $\vee$, $\cap$ matches $\wedge$.

## Part 3 — The general law of addition (00:03:07–00:05:36)

Slide 20:

$$P(A \cup B) = P(A) + P(B) - P(A \cap B)$$

Why the minus? "we've kind of double counted the intersection. So you have to subtract one of those" (00:03:34). Adding $P(A)$ and $P(B)$ counts the overlap once inside $A$ and once inside $B$.

**Worked example, slide 21: queen or red, from 52 cards.** First the counts in a table:

| | Red | Black | Total |
|---|---|---|---|
| Queen | 2 | 2 | 4 |
| Not a queen | 24 | 24 | 48 |
| **Total** | 26 | 26 | 52 |

One step at a time:

| Step | Question | Value |
|---|---|---|
| 1 | How many queens? | $P(Q) = 4/52$ |
| 2 | How many red cards? | $P(R) = 26/52$ |
| 3 | How many cards are both (red queens)? | $P(Q \cap R) = 2/52$ |
| 4 | Add steps 1 and 2, take off step 3 | $4/52 + 26/52 - 2/52 = 28/52$ |
| 5 | As a decimal | $28/52 = 0.5385$, a 53.85% chance |

**Check by counting directly** (the lecturer's own check, 00:05:04): all 26 red cards, plus the 2 queens that are *not* red = 28 cards. ✓

> "if you were just to add these [two] together, you're double counting the red queens." (00:05:20)

## Part 4 — Mutually exclusive events (00:05:36–00:06:47)

Slide 22: $A$ and $B$ are **mutually exclusive** (or **disjoint**) "if their intersection is the empty set". In plain words, they can't both happen. The empty set is written $\phi$:

$$\text{If } A \cap B = \phi \text{, then } P(A \cap B) = 0$$

Slide examples: customer age under 21 / over 65; border collie / golden retriever; corporation / sole proprietorship.

With no overlap there's nothing to subtract, which gives the **special law of addition** (slide 23):

$$P(A \cup B) = P(A) + P(B) \qquad (\text{mutually exclusive only})$$

**Worked example, slide 23:** $P(\text{under 21}) = 0.28$ and $P(\text{over 65}) = 0.12$, so $P(\text{under 21 or over 65}) = 0.28 + 0.12 = 0.40$.

> [!warning] Audio slip
> The lecturer says "an overall result of .48" (00:06:41). The slide's $0.40$ is right: $0.28 + 0.12 = 0.40$.

## Part 5 — Collectively exhaustive and binary events (00:06:47–00:07:59)

Slide 24:

| Term | Plain meaning | Example |
|---|---|---|
| **Collectively exhaustive** | between them, the events cover the whole sample space | the five payment methods: credit card $A$, debit card $B$, cash $C$, cheque $D$, gift card $G$ |
| **Binary events** | two events that are mutually exclusive *and* exhaustive | a car repair is covered by the warranty ($A$) or not ($A'$); a card transaction is fraud or not |

"binary comes [up] so frequently that it's worth mentioning" (00:07:30). Any event and its complement form a binary pair.

## Part 6 — Conditional probability (00:07:59–00:13:12)

Slide 25: the probability of $A$ *given* that $B$ has occurred, read "the probability of $A$ given $B$":

$$P(A \mid B) = \frac{P(A \cap B)}{P(B)} \qquad \text{for } P(B) > 0$$

**Why $P(B) > 0$?** Division by zero, and also logic: "$B$ has to have occurred", so it can't be an event with probability 0 (00:08:48).

**Why the formula looks like that** (slide 26, 00:09:08). Once you know $B$ happened, "the whole space … will shrink down to" $B$. All that's left of $A$ is the overlap with $B$. So the answer is "the size of this [overlap] divided by the size of" $B$.

```mermaid
flowchart LR
    S["Before: the whole box S<br/>has probability 1"] -->|"we learn B happened"| B["After: only B is left<br/>B is the new whole"]
    B --> Q["P(A | B) = overlap ÷ B<br/>= P(A ∩ B) / P(B)"]
```

Put as a question with numbers: "of the $B$ cases, what share are also $A$?"

**Worked example, slides 27–28: unemployment and dropping out.**

> Of the population age 16–21 and not in college, 13.50 percent are unemployed, 29.05 percent are high school dropouts, and 5.32 percent are unemployed high school dropouts. What is the conditional probability that a member of this population is unemployed, given that the person is a high school dropout?

The lecturer's advice: "you need to kind of put this into the … correct numerical format" (00:10:57). The age range "doesn't really make any difference to us".

| Step | What to do | Result |
|---|---|---|
| 1 | Name the events | $U$ = unemployed, $D$ = high school dropout |
| 2 | Percent → probability (÷ 100) | $P(U) = 0.1350$, $P(D) = 0.2905$, $P(U \cap D) = 0.0532$ |
| 3 | Which one is "given"? | $D$, so $D$ goes on the bottom |
| 4 | Divide | $P(U \mid D) = 0.0532 / 0.2905 = 0.1831$ |

So 18.31% of dropouts are unemployed, against 13.50% of the whole group. "knowing that someone is a high school dropout alters the probability that the person is unemployed" (slide 28). Conditioning "provides you with more information, which can change the overall probabilities" (00:12:50).

Check with a number: $0.1831 \times 0.2905 = 0.0532$. ✓ (This is just step 4 undone, and it leads straight into Part 7.)

## Part 7 — The general law of multiplication (00:13:12–00:15:24)

Multiply both sides of the conditional formula by $P(B)$ (00:13:25). Slide 29:

$$P(A \cap B) = P(A \mid B)\,P(B)$$

In words: the chance of both = the chance of $B$ × the chance of $A$ once $B$ has happened.

**Worked example, slides 30–31: video games.**

> Suppose 30 percent of video games are purchased as digital content. Of those games purchased as digital content, 47 percent are acquired from a gaming website. What is the joint probability that a video game was purchased as digital content through a gaming website?

| Step | What to do | Result |
|---|---|---|
| 1 | Name the events | $D$ = bought as digital content, $G$ = bought through a gaming website |
| 2 | "30 percent of video games" is about all games | $P(D) = 0.30$ |
| 3 | "*Of those* digital games, 47 percent" is about digital games only | $P(G \mid D) = 0.47$ |
| 4 | Multiply | $P(D \cap G) = 0.30 \times 0.47 = 0.141$ |

So 14.1% of all video games are digital *and* from a gaming website.

> [!warning] Read "of those" as "given"
> The 47% isn't $P(G)$. A gaming website can also sell you a disc in the post (00:14:36), so $P(G)$ is a different number. "Of those …" signals a conditional.

## Part 8 — Odds (00:15:29–00:17:06)

Slide 32:

| Name | Formula | Plain meaning |
|---|---|---|
| Odds in favour of $A$ | $\dfrac{P(A)}{P(A')} = \dfrac{P(A)}{1 - P(A)}$ | chance it happens ÷ chance it doesn't |
| Odds against $A$ | $\dfrac{P(A')}{P(A)} = \dfrac{1 - P(A)}{P(A)}$ | the reciprocal (flip it upside down) |

Slide 33: in horse racing, odds are quoted *against* winning. Odds against of "$b$ to $a$" mean

$$P(A) = \frac{a}{a + b}$$

**Worked example:** a horse at 4 to 1 against: $b = 4$, $a = 1$, so $P(\text{win}) = 1/(4 + 1) = 1/5 = 0.20$, a 20% chance. Check by going back: odds against $= 0.8 / 0.2 = 4$, i.e. 4 to 1. ✓

The lecturer mentions **log odds** ("taking the logs actually makes it nice … both positive and negative values") but says "we won't go into that" (00:16:12). He prefers probabilities between 0 and 1 to percentages (00:17:02).

## Part 9 — Independent events (00:17:14–00:20:09)

Slide 34: when $P(A)$ differs from $P(A \mid B)$, the events are **dependent**. When knowing $B$ "does *not* affect the probability that event $A$ will occur", they are **independent**:

$$A \text{ is independent of } B \iff P(A \mid B) = P(A)$$

The lecturer's example: whether he wears blue socks has no effect on whether he takes the tube all the way to work or walks part of it (00:17:45). Slide example: texting among high school students, independent of gender.

Put $P(A)$ in place of $P(A \mid B)$ in the multiplication law (slide 35) and you get the **special law of multiplication**:

$$P(A \cap B) = P(A)\,P(B) \qquad (\text{independent only})$$

He notes that naive Bayes classifiers, which you'll meet in other modules, "always assume some sort of conditional independence" (00:18:11).

**Worked example, slide 36: dessert and a bottled drink.** $P(D) = 0.08$ (dessert), $P(B) = 0.14$ (bottled beverage), $P(D \cap B) = 0.0112$. Are they independent?

| Step | What to do | Result |
|---|---|---|
| 1 | Multiply the single probabilities | $0.08 \times 0.14 = 0.0112$ |
| 2 | Compare with the given joint | $0.0112 = 0.0112$ |
| 3 | Verdict | equal, so independent |

"purchasing the beverage gives you no actual information about whether they're going to buy a dessert" (00:19:56).

> [!note] Not from the lecture
> The same test from the other side: $P(D \mid B) = 0.0112 / 0.14 = 0.08 = P(D)$. Knowing $B$ left $P(D)$ unchanged, which is the definition on slide 34.

## Part 10 — Redundancy (00:20:09–00:21:22)

Slide 37: the space shuttle had three flight computers, each with a 0.03 chance of failure (3 in 100 missions). *If* they fail independently:

| Computers | $P(\text{all fail})$ | In words |
|---|---|---|
| 1 | $0.03$ | 3 in 100 |
| 2 | $0.03 \times 0.03 = 0.0009$ | 9 in 10,000 |
| 3 | $0.03 \times 0.03 \times 0.03 = 0.000027$ | 27 in 1,000,000 |

> [!warning] Slide slip
> Slide 37 ends "$= .00027$, or 27 in 1,00,000 missions". The product is $0.000027$, as slide 38 says: 27 in 1,000,000.

The catch is that they must really be independent. "if all the computers are connected to the same electrical power source, if the power source goes, then they all fail together" (00:21:04). So the product is "a very optimistic view of what the probability of failure would be" (00:21:22). Slide 38 adds that on one mission two of the three computers really did fail.

## Common slips

> [!warning] Common slips
> - **Adding without taking off the overlap.** Queen or red is $28/52$, not $30/52$. Use the special law only when the events can't happen together.
> - **Putting the wrong event on the bottom.** In $P(A \mid B)$, the event after the bar ($B$, the one you *know*) is the denominator.
> - **Mixing up $P(A \mid B)$ and $P(B \mid A)$.** $P(\text{unemployed} \mid \text{dropout}) = 0.1831$; $P(\text{dropout} \mid \text{unemployed}) = 0.0532 / 0.1350 = 0.394$. Different questions, different answers.
> - **Reading "of those, 47%" as an unconditional probability.** It's $P(G \mid D)$.
> - **Multiplying without checking independence.** $P(A)P(B)$ works for "and" only when the events are independent. Otherwise use $P(A \mid B)P(B)$.
> - **Mixing up mutually exclusive and independent.** Mutually exclusive events (with non-zero probabilities) are *dependent*: if one happens, the other's probability drops to 0.
> - **Odds aren't probabilities.** 4 to 1 against is $P = 0.2$, not $0.25$ or $4$.

## Practice

Try first, then click to reveal.

1. **Recall:** $P(A) = 0.3$. What is $P(A')$?

> [!success]- Answer
> $1 - 0.3 = 0.7$.

2. **Compute:** from 52 cards, find $P(\text{king or heart})$.

> [!success]- Answer
> $4/52 + 13/52 - 1/52 = 16/52 = 0.3077$. The king of hearts is counted in both groups, so take it off once.

3. **Spot the slip:** "$P(\text{under 21}) = 0.28$, $P(\text{over 65}) = 0.12$, so $P(\text{either}) = 0.48$."

> [!success]- Answer
> $0.28 + 0.12 = 0.40$. The special law is correct here, since the events can't overlap, but the sum was wrong.

4. **Classify:** mutually exclusive or not? (a) a card is a queen / a card is red; (b) a customer is under 21 / over 65; (c) a die shows an even number / a die shows 3.

> [!success]- Answer
> (a) not, the two red queens are in both; (b) mutually exclusive; (c) mutually exclusive, since 3 is odd.

5. **Compute:** $P(A \cap B) = 0.12$ and $P(B) = 0.4$. Find $P(A \mid B)$.

> [!success]- Answer
> $0.12 / 0.4 = 0.3$.

6. **Compute:** 60% of customers shop online. Of those who shop online, 25% use a phone. What share of all customers shop online with a phone?

> [!success]- Answer
> $P(O) = 0.6$, $P(\text{Ph} \mid O) = 0.25$, so $P(O \cap \text{Ph}) = 0.25 \times 0.6 = 0.15$, i.e. 15%.

7. **Independent or not?** $P(A) = 0.5$, $P(B) = 0.4$, $P(A \cap B) = 0.3$.

> [!success]- Answer
> $0.5 \times 0.4 = 0.2 \ne 0.3$, so dependent. Also $P(A \mid B) = 0.3/0.4 = 0.75 \ne 0.5$: knowing $B$ makes $A$ more likely.

8. **Compute (odds):** a horse is 3 to 1 against. What is its probability of winning? What are the odds in favour?

> [!success]- Answer
> $P = 1/(3 + 1) = 0.25$. Odds in favour $= 0.25 / 0.75 = 1/3$, i.e. 1 to 3.

9. **Compute:** two independent backup pumps each fail with probability 0.1. What is the chance both fail? What assumption makes the answer optimistic?

> [!success]- Answer
> $0.1 \times 0.1 = 0.01$. It assumes independence; a shared power supply or shared fault would make a joint failure more likely.

10. **Explain why:** why does the formula for $P(A \mid B)$ require $P(B) > 0$?

> [!success]- Answer
> You can't divide by 0. And logically, "given $B$ happened" makes no sense for an event that can never happen.

11. **Spot the slip:** "$P(\text{dropout} \mid \text{unemployed}) = 0.1831$, same as before."

> [!success]- Answer
> The condition is now "unemployed", so divide by $P(U)$: $0.0532 / 0.1350 = 0.394$. The order inside $P(\cdot \mid \cdot)$ matters.

12. **Exam-style:** in a firm, 40% of staff work remotely, 25% are managers, and 10% are remote managers. (a) $P(\text{remote or manager})$? (b) $P(\text{remote} \mid \text{manager})$? (c) Are "remote" and "manager" independent?

> [!success]- Answer
> (a) $0.40 + 0.25 - 0.10 = 0.55$. (b) $0.10 / 0.25 = 0.40$. (c) Yes: $P(R \mid M) = 0.40 = P(R)$; equivalently $0.40 \times 0.25 = 0.10 = P(R \cap M)$.

## Next

[[25 Contingency tables and tree diagrams]]: read marginal, joint and conditional probabilities straight off a table of counts, and draw the same information as a tree. Lesson plan: [[27 Probability teaching prep]].
