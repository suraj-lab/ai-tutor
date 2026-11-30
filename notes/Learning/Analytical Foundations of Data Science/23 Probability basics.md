---
topic: Analytical Foundations of Data Science (BUCI091H7), Statistics 2.1, random experiments, sample spaces, events, three ways to assign a probability
lecture: "lectures/BUCI091H7/Sec 2_1_default.txt"
status: notes written, not yet taught or practised
---
# Probability basics

**The question:** descriptive statistics tell us facts about the data we have. How do we put a number on something we *don't know yet*, like the next coin flip?
**The answer:** list everything that could happen (the sample space), pick the outcomes you care about (an event), and give that event a number between 0 and 1. You get the number by counting repeats (empirical), by reasoning (classical) or by informed judgement (subjective).

> [!tip] The one idea
> **A probability is a share of the whole, and the whole is 1.** One of the outcomes *must* happen, so the shares of all the simple outcomes add up to exactly 1. If your numbers add up to something else, divide each by the total (as you would to turn counts into proportions).

Video length 16:54. Timestamps are `hh:mm:ss` in `Sec 2_1_default.txt` (subtitles extracted from `Sec 2_1_default_d1a2f35f.mp4`). Slide numbers 4–17 were read from video frames. The transcript often hears "probability" as "property"; quotes below fix that in [brackets]. Next note: [[24 Rules of probability]].

> [!note] Not from the lecture
> The worked checks and the practice questions are mine. Where the audio and the slide disagree, I say which one I used.

## Part 1 — Why probability (00:00:01–00:00:30)

Week 6 was description: "measurements of data sets just as facts about specific datasets". What it can't do:

> "what we can't do at this stage is reason about our uncertainty, and this is what [probability is] useful [for]." (00:00:22)

This links back to [[19 Statistics and types of data]]: descriptive statements are facts, inferential ones are leaps. Probability is the tool for saying how big a leap is.

## Part 2 — Random experiments and sample spaces (00:00:30–00:04:05)

**Random experiment** (slide 4): "an observational process whose results cannot be known in advance." (00:00:37)

- Plain words: something you watch happen without interfering, where you can't know the result beforehand. "If we know the outcome of an experiment, we don't need to do it."
- Slide example: a customer walks into a Lexus dealership. Will they buy? How much will they spend?

**Sample space** $S$: "the set of all possible outcomes" (00:01:25). Every possible outcome has to be listed or described by a rule.

| Experiment                                   | Sample space                                                                | Size               |
| -------------------------------------------- | --------------------------------------------------------------------------- | ------------------ |
| Flip a coin                                  | $S = \{\text{heads}, \text{tails}\}$                                        | 2                  |
| Supermarket payment method (slide 4)         | $S = \{\text{cash}, \text{debit card}, \text{credit card}, \text{cheque}\}$ | 4                  |
| Roll one die (slide 5)                       | $S = \{1, 2, 3, 4, 5, 6\}$                                                  | 6                  |
| Roll two dice (slide 5)                      | all pairs $(1,1), (1,2), \dots, (6,6)$                                      | $6 \times 6 = 36$  |
| Length of a phone call (slide 6, continuous) | $S = \{\text{all } X \text{ such that } X \ge 0\}$                          | can't be listed    |
| YouTube hits in a day (slide 6, discrete)    | $S = \{\text{all } X \text{ such that } X = 0, 1, 2, \dots\}$               | countably infinite |

**The curly brackets mean a set:** "a list of items where the order doesn't matter and all the items have to be unique." (00:01:38)

**Two dice, as a grid.** First die down the side, second die along the top. Each cell is one outcome, e.g. (2, 5) means the first die shows 2 and the second shows 5:

| | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| **1** | (1,1) | (1,2) | (1,3) | (1,4) | (1,5) | (1,6) |
| **2** | (2,1) | (2,2) | (2,3) | (2,4) | (2,5) | (2,6) |
| **3** | (3,1) | (3,2) | (3,3) | (3,4) | (3,5) | (3,6) |
| **4** | (4,1) | (4,2) | (4,3) | (4,4) | (4,5) | (4,6) |
| **5** | (5,1) | (5,2) | (5,3) | (5,4) | (5,5) | (5,6) |
| **6** | (6,1) | (6,2) | (6,3) | (6,4) | (6,5) | (6,6) |

"sample sizes can grow quite large if we have multiple moving parts" (00:02:26).

**A sample space may be bigger than you need.** For YouTube hits, it doesn't matter that the set includes numbers you'll never see: "we can assign zero probabilities to the ones we're not interested in." (00:03:26)

**The Python link.** The lecturer points out that the rule notation "all $X$ such that …" "was the inspiration of the list comprehension" in Python (00:03:54). We haven't used list comprehensions in [[Principles of Programming/00 Progress|Principles of Programming]], so this is a side remark only.

## Part 3 — Events (00:04:05–00:05:06)

Slide 7: "An **event** is any subset of outcomes in the sample space."

| Word | Plain meaning | Die example |
|---|---|---|
| Simple (elementary) event | exactly one outcome | "roll a 4" $= \{4\}$ |
| Compound event | two or more simple events together | "roll an even number" $= \{2, 4, 6\}$ |

For a discrete sample space, "the set of all simple events is basically the sample space": $S = \{E_1, E_2, \dots, E_n\}$ (00:04:29).

**Why bother naming events?** "what we want to do now is to define [probability] in terms of these … events." (00:05:06) We give the number to an event, not to the experiment.

## Part 4 — What a probability is (00:05:06–00:07:14)

Slide 8: the probability of event $A$ is written $P(A)$ and

$$0 \le P(A) \le 1$$

| Value | Meaning, in the lecturer's words |
|---|---|
| $P(A) = 0$ | "the event cannot occur" |
| $P(A) = 1$ | "absolutely certain to occur" |

**Why 0 to 1, not 0 to 100?** "it allows us to use addition and multiplication to do logical [combinations] of ors and ands" (00:05:40). That is the whole of the next lecture ([[24 Rules of probability]]).

**The simple events add up to 1** (slide 9):

$$P(S) = P(E_1) + P(E_2) + \dots + P(E_n) = 1$$

> "If they don't all add up to one, that means there's a possibility that none of the events can occur." (00:06:20)

**Worked example, slide 9.** Payment methods on a shopping spree, as percentages. Divide each by 100:

| Method | Percent | Probability |
|---|---|---|
| credit card | 32% | 0.32 |
| debit card | 15% | 0.15 |
| cash | 35% | 0.35 |
| cheque | 18% | 0.18 |
| **Sum** | **100%** | **1.00** |

**Normalising counts** (00:06:25): if you have raw counts, "divide by the overall sum" and you get probabilities. Check with numbers: counts 3, 5, 2. The total is 10, so the probabilities are $3/10 = 0.3$, $5/10 = 0.5$ and $2/10 = 0.2$, which add up to 1. ✓

> [!note] Not from the lecture
> This is the same move as relative frequency in a histogram ([[20 Describing data visually]]): count ÷ total.

## Part 5 — Three ways to assign a probability (00:07:29–00:08:06)

Slide 10:

| Approach | How the number is found | Slide example |
|---|---|---|
| **Empirical** (frequentist) | repeat the experiment many times and count | "3.2 percent chance of twins in a randomly chosen birth" |
| **Classical** (a priori) | logic, before doing anything | "50 percent chance of heads on a coin flip" |
| **Subjective** | informed opinion or judgement | "60 percent chance that Toronto will bid for the 2024 Winter Olympics" |

## Part 6 — The empirical approach (00:08:06–00:10:38)

Slide 11: count the frequency $f$ of the outcome, divide by the number of observations $n$:

$$P(A) = \frac{f}{n}$$

"We just count how many times that has occurred over the total number of experiments that we've done. And this will give us our probability estimate." (00:08:16)

**Bar-code scanner** (slide 11): each scan is a yes/no experiment.

$$P(\text{a missed scan}) = \frac{\text{number of missed scans}}{\text{number of items scanned}}$$

**Worked examples, slide 12:**

| Story | Event | $f / n$ | $P$ |
|---|---|---|---|
| A manufacturer interviewed 280 workers and hired 70 | $H$ = a randomly chosen interviewee was hired | $70 / 280$ | $0.25$ |
| 2,118 out of 100,000 Americans live to 100 or older | $C$ = a randomly chosen American lives to 100+ | $2{,}118 / 100{,}000$ | $0.02118$ |

> [!warning] Slide slip
> Slide 12 prints $2{,}118 / 100{,}000 = 0.2118$. That is ten times too big: $100{,}000 \times 0.2118 = 21{,}180$. The correct value is $0.02118$, about 2 in 100. Check with a number: $0.02 \times 100{,}000 = 2{,}000$, close to 2,118. ✓

**Notation:** $P(H)$ reads "the probability of event $H$"; the event goes in the brackets (00:09:28).

## Part 7 — The law of large numbers (00:10:38–00:14:29)

When you repeat an experiment, each repeat is a **trial**. Slide 13:

> "as the number of trials of a random experiment increases, the average of the outcomes will approach the expected value."

"the more trials we do, the more it's going to go towards what effectively is the true probability." (00:11:02)

**The coin-flip plots (slide 14).** The proportion of heads after each flip. The lecturer's first flips were H, H, H, T, T:

| Flip | Result | Heads so far | Proportion |
|---|---|---|---|
| 1 | H | 1 | $1/1 = 1$ |
| 2 | H | 2 | $2/2 = 1$ |
| 3 | H | 3 | $3/3 = 1$ |
| 4 | T | 3 | $3/4 = 0.75$ |
| 5 | T | 3 | $3/5 = 0.6$ |

The slide has four panels: 10, 20, 50 and 200 flips. The line wanders a lot early, then settles near the red line at 0.5. It hit exactly 0.5 at flip 10, but "that's kind of more luck than judgement" (00:12:28). With 200,000 flips "the fluctuations will be really, really tiny" (00:13:16).

```mermaid
flowchart LR
    F["few trials:<br/>proportion jumps around"] --> M["more trials:<br/>wobbles shrink"] --> L["many trials:<br/>settles at the true value (0.5)"]
```

**The second half of the law** (slide 13): "As the sample size increases, there is an increased probability that any event (even an unlikely one) will occur." The lottery: one ticket almost never wins, but "several million people do buy lottery tickets", which is like several million trials, so "at least someone winning becomes very likely" (00:14:07).

## Part 8 — The classical approach (00:14:29–00:16:19)

Slide 15: "*A priori* … probabilities are based on logic, not experience." You don't need to run the experiment.

**Worked example, slide 16: two dice adding up to 7.** In the 36-cell grid (Part 2), the cells that add up to 7 are on one diagonal:

| First die | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Second die | 6 | 5 | 4 | 3 | 2 | 1 |

That's 6 cells, so

$$P(\text{rolling a seven}) = \frac{\text{outcomes with 7 dots}}{\text{outcomes in the sample space}} = \frac{6}{36} = 0.1667$$

The lecturer adds a condition: this works "provided the two [rolls] are independent of each other, which we'll come to later" (00:15:45). See [[24 Rules of probability]], Part 9.

**Symmetry.** "the dice has six sides, no side has preferred rolling … by just argument of symmetry you could say, well, it's a one in six chance" (00:16:03).

## Part 9 — The subjective approach (00:16:19–00:16:53)

Slide 17: "someone's informed judgment about the likelihood of an event. It is used when there is no repeatable random experiment." The examples are Ford's supplier meeting a deadline, a truck program's return on investment, and Ford's share price rising in 30 days.

"This may feel as if it's a really bad way, but sometimes that's all you can do." (00:16:24) A better version gives a *spread* of probabilities ("I reckon it's somewhere between 0.1 and 0.9") instead of a single number, and "that's actually [what] underpins a whole array of Bayesian statistics" (00:16:45). Bayes comes in [[26 Bayes theorem and counting]].

## Common slips

> [!warning] Common slips
> - **Probabilities that don't add up to 1.** List every simple outcome and add them up. If the total isn't 1, something is missing or counted twice.
> - **A probability above 1 or below 0.** It can't happen. $P(A) = 1.2$ means a mistake.
> - **A decimal point slip with large denominators** (slide 12 itself: $2118/100000$ is $0.02118$). Multiply back to check.
> - **Two dice have 36 outcomes, not 12 or 11.** (2, 5) and (5, 2) are different cells.
> - **"Exactly half at flip 10" doesn't mean the coin is proven fair.** A few trials can land on any value. The law of large numbers is about many trials.
> - **The classical approach needs equally likely outcomes.** A loaded die breaks the symmetry argument.

## Practice

Try first, then click to reveal.

1. **Recall:** what is a sample space? Write it for one coin flip.

> [!success]- Answer
> The set of all possible outcomes of the experiment. $S = \{\text{heads}, \text{tails}\}$.

2. **Recall:** what is the difference between a simple event and a compound event? Give one of each for one die.

> [!success]- Answer
> A simple event is one outcome, e.g. $\{4\}$. A compound event has two or more, e.g. "an odd number" $= \{1, 3, 5\}$.

3. **Compute:** a café counts 60 payments: 12 cash, 18 card, 30 phone. Turn the counts into probabilities and check they add up to 1.

> [!success]- Answer
> $12/60 = 0.2$, $18/60 = 0.3$, $30/60 = 0.5$. $0.2 + 0.3 + 0.5 = 1$. ✓ (Divide by the total, slide 9.)

4. **Classify:** empirical, classical or subjective? (a) "A fair die lands on 6 with probability 1/6." (b) "Of 1,000 parcels, 12 arrived late, so the chance of a late parcel is 0.012." (c) "I think there's a 70% chance our app launches on time."

> [!success]- Answer
> (a) classical, from symmetry; (b) empirical, $f/n$; (c) subjective, an informed opinion with no repeatable experiment.

5. **Compute:** a scanner reads 500 items and misses 4. Estimate $P(\text{missed scan})$.

> [!success]- Answer
> $4/500 = 0.008$ (empirical $f/n$).

6. **Spot the slip:** "2,118 out of 100,000 live to 100, so $P(C) = 0.2118$." What is wrong?

> [!success]- Answer
> The decimal point is one place out. $2118/100000 = 0.02118$. Check: $0.2118 \times 100{,}000 = 21{,}180$, not 2,118.

7. **Compute:** flips go T, H, H, T, H. Write the running proportion of heads after each flip.

> [!success]- Answer
> $0/1 = 0$, $1/2 = 0.5$, $2/3 = 0.667$, $2/4 = 0.5$, $3/5 = 0.6$.

8. **Compute (classical):** with two dice, find $P(\text{sum} = 2)$ and $P(\text{sum} = 11)$.

> [!success]- Answer
> Sum 2: only (1,1), so $1/36 = 0.0278$. Sum 11: (5,6) and (6,5), so $2/36 = 0.0556$.

9. **Explain why:** why must the probabilities of all simple events add up to exactly 1?

> [!success]- Answer
> One of them must happen when you run the experiment. A total below 1 would leave a chance that nothing happens, and a total above 1 would count some chance twice.

10. **Explain why:** the chance that *your* lottery ticket wins is tiny. Why is it still likely that *someone* wins?

> [!success]- Answer
> Millions of tickets act like millions of trials. The law of large numbers says that with enough trials, even an unlikely event becomes likely to happen at least once.

11. **Explain:** why can't you list the sample space for "length of a phone call"? How does the slide write it instead?

> [!success]- Answer
> It's continuous: any value from 0 upwards, with no gaps, so there's no list. The slide writes it as a rule: $S = \{\text{all } X \text{ such that } X \ge 0\}$.

12. **Exam-style:** a die is rolled 60 times and shows 6 fourteen times. Give the empirical and the classical estimate of $P(6)$. Which one would you expect the empirical estimate to approach with 60,000 rolls, and why?

> [!success]- Answer
> Empirical: $14/60 = 0.233$. Classical: $1/6 = 0.167$. If the die is fair, the empirical value should settle near 0.167 as the number of trials grows (the law of large numbers). If it stays near 0.233 with 60,000 rolls, the die is probably not fair.

## Next

[[24 Rules of probability]]: complements, "or" and "and", the addition and multiplication laws, conditional probability, odds and independence. Lesson plan: [[27 Probability teaching prep]].
