---
topic: Analytical Foundations of Data Science (BUCI091H7), Statistics 2.3, contingency tables, marginal, joint and conditional probabilities, relative frequencies, tree diagrams
lecture: "lectures/BUCI091H7/Sec 2_3_default.txt"
status: notes written, not yet taught or practised
---
# Contingency tables and tree diagrams

**The question:** we have counts for two variables at once, say MBA program and engagement level. How do we read the marginal, joint and conditional probabilities without mixing them up?
**The answer:** put the counts in a table with row and column totals. The **numerator** is the count you want. The **denominator** tells you which kind of probability it is: the grand total gives a marginal or joint probability, and a row or column total gives a conditional one.

> [!tip] The one idea
> **Ask "out of whom?"** If the answer is "out of everyone" (360 students), divide by the grand total. If the answer is "out of the executive students only" (37), you're inside one row: that's a conditional probability. The same cell, 15, gives $15/360$ (joint) or $15/37$ (conditional), depending on who you are counting among.

Video length 11:21. Timestamps are `hh:mm:ss` in `Sec 2_3_default.txt`. Slides 39–46 were read from video frames; the audio garbles most of the numbers, so every number below is from the slides. Previous note: [[24 Rules of probability]]. Next: [[26 Bayes theorem and counting]].

> [!note] Not from the lecture
> The number checks, the "out of whom?" phrasing and the practice questions are mine.

## Part 1 — The contingency table (00:00:06–00:03:38)

Slide 39: a **contingency table** is "a cross-tabulation of frequencies into rows and columns". Each cell "shows a count of data values that lie in each cell". A table with $r$ rows and $c$ columns has $rc$ cells and is called an $r \times c$ table.

**The MBA table** (slide 39). 360 MBA graduates, by program ($M_1$ full time, $M_2$ part time, $M_3$ executive) and engagement ($E_1$ low, $E_2$ medium, $E_3$ high):

| MBA program | Low $(E_1)$ | Medium $(E_2)$ | High $(E_3)$ | Row total |
|---|---|---|---|---|
| Full time $(M_1)$ | 210 | 20 | 5 | 235 |
| Part time $(M_2)$ | 64 | 17 | 7 | 88 |
| Executive $(M_3)$ | 6 | 16 | 15 | 37 |
| **Column total** | 280 | 53 | 27 | **360** |

The raw data would have one row per student with two columns: program and engagement level (00:01:27). The table counts how many students fall in each combination. It's a $3 \times 3$ table with 9 cells.

**What the totals mean** (00:01:46):

- **Row total**: everyone on that program, whatever their engagement. $210 + 20 + 5 = 235$ full-time students, because "a student can either be low engagement, medium or high, [it] can be nothing else".
- **Column total**: everyone at that engagement level, whatever their program. $210 + 64 + 6 = 280$ low-engagement students.
- **Grand total** (bottom right): every student, 360.

"This process of summing over a particular feature is called **marginalisation**" (00:02:42). It's called that because the totals are written in the margins.

**Check:** the row totals and the column totals must both add up to the grand total (00:03:24).

| Row totals | Column totals |
|---|---|
| $235 + 88 + 37 = 360$ ✓ | $280 + 53 + 27 = 360$ ✓ |

## Part 2 — Marginal probabilities (00:03:38–00:04:51)

Slide 40: "The **marginal probability** of an event is a relative frequency that is found by dividing a row or column total by the total sample size." It's about *one* variable; you've summed out the other.

| Question | Numerator | Denominator | Value |
|---|---|---|---|
| $P(E_1)$: a randomly chosen graduate has low engagement | column total 280 | 360 | $0.7778$ |
| $P(E_3)$: high engagement | column total 27 | 360 | $0.0750$ |
| $P(M_2)$: on the part-time program | row total 88 | 360 | $0.2444$ |

"if I just grabbed one of those students by the collar, the probability that [they were] a low engagement student would be 280 divided by 360" (00:04:10).

## Part 3 — Joint probabilities (00:04:51–00:05:30)

Slide 41: "A **joint probability** represents the intersection of two events." It comes from one *cell* divided by the grand total.

$$P(M_2 \cap E_2) = \frac{17}{360} = 0.0472$$

"There is less than a 5 percent chance that an MBA alumnus is both a graduate of the part-time program and engaged at a medium level." (slide 41)

## Part 4 — Conditional probabilities (00:05:30–00:06:26)

Slide 42: "When we restrict ourselves to a single row or column (the condition), we can calculate **conditional probabilities**."

Restrict to the 37 executive graduates (row 3). How many are highly engaged? 15.

$$P(E_3 \mid M_3) = \frac{15}{37} = 0.4054$$

"There is about a 40 percent chance that an executive MBA will be highly engaged."

This is the same as the formula from [[24 Rules of probability]], Part 6, because both totals are divided by 360 and the 360s cancel:

$$P(E_3 \mid M_3) = \frac{P(E_3 \cap M_3)}{P(M_3)} = \frac{15/360}{37/360} = \frac{15}{37}$$

**A row or a column?** The lecturer's second example (00:06:16) uses a *column*: "64 divided by 280". The 280 is the low-engagement column, so this is $P(M_2 \mid E_1)$: of the low-engagement graduates, what share are part time? Swap the condition and you get a different number:

| Question in words | Which line is "the whole"? | Calculation | Value |
|---|---|---|---|
| Of the low-engagement graduates, what share are part time? $P(M_2 \mid E_1)$ | column $E_1$, 280 | $64 / 280$ | $0.2286$ |
| Of the part-time graduates, what share have low engagement? $P(E_1 \mid M_2)$ | row $M_2$, 88 | $64 / 88$ | $0.7273$ |

## Part 5 — The denominator decides (00:05:58–00:06:26)

> "depending on [what you] use as your numerator and denominator tells you what type of situation it is" (00:05:58)

```mermaid
flowchart TD
    Q["What are you dividing by?"] --> G["The grand total (360)"]
    Q --> R["A row or column total (e.g. 37)"]
    G --> GM["numerator is a row or column total:<br/>MARGINAL, e.g. 280/360"]
    G --> GJ["numerator is one cell:<br/>JOINT, e.g. 17/360"]
    R --> C["numerator is a cell in that row or column:<br/>CONDITIONAL, e.g. 15/37"]
```

## Part 6 — Relative frequencies (00:06:47–00:07:23)

Slide 43: divide every cell by the grand total $n = 360$ "to get the **relative frequencies**". The upper left cell becomes $210 / 360 = 0.5833$.

| MBA program | Low $(E_1)$ | Medium $(E_2)$ | High $(E_3)$ | Row total |
|---|---|---|---|---|
| Full time $(M_1)$ | .5833 | .0556 | .0139 | .6528 |
| Part time $(M_2)$ | .1778 | .0472 | .0194 | .2444 |
| Executive $(M_3)$ | .0167 | .0444 | .0417 | .1028 |
| **Column total** | .7778 | .1472 | .0750 | **1.0000** |

Now the table reads directly: the **cells are joint probabilities**, the **margins are marginal probabilities**, and everything adds up to 1, "because these are all the possible event combinations" (slide 43). "It just makes it more convenient" (00:07:09).

> [!note] Not from the lecture
> A conditional probability from this table is a cell ÷ its row (or column) total: $P(E_3 \mid M_3) = 0.0417 / 0.1028 = 0.4056$. That's $0.4054$ up to rounding in the four-decimal table.

## Part 7 — Tree diagrams (00:07:23–00:11:20)

Slide 44: a **tree diagram** (or **decision tree**) "helps to visualize all possible outcomes. Start with a contingency table."

**The fund table** (slide 44): 44 funds by type and **expense ratio** (how much of your money the fund spends on running itself; "the more your hard earned money is being spent on them buying expensive lattes", 00:07:57).

| Expense ratio | Bond fund $(B)$ | Stock fund $(S)$ | Row total |
|---|---|---|---|
| Low $(L)$ | 11 | 3 | 14 |
| Medium $(M)$ | 7 | 9 | 16 |
| High $(H)$ | 3 | 11 | 14 |
| **Column total** | 21 | 23 | **44** |

**Step 1: the first branches are marginal probabilities** (00:08:47). $P(B) = 21/44 = 0.4773$ and $P(S) = 23/44 = 0.5227$.

**Step 2: the second branches are conditional probabilities** (slide 45). Stay inside one column:

| Given a bond fund (out of 21) | Given a stock fund (out of 23) |
|---|---|
| $P(L \mid B) = 11/21 = 0.5238$ | $P(L \mid S) = 3/23 = 0.1304$ |
| $P(M \mid B) = 7/21 = 0.3333$ | $P(M \mid S) = 9/23 = 0.3913$ |
| $P(H \mid B) = 3/21 = 0.1429$ | $P(H \mid S) = 11/23 = 0.4783$ |
| sum 1.0000 | sum 1.0000 |

**Step 3: multiply along a path to get a joint probability** (the multiplication law, slide 46).

```mermaid
flowchart LR
    Start(("44 funds")) -- "P(B) = .4773" --> B["Bond"]
    Start -- "P(S) = .5227" --> S["Stock"]
    B -- "P(L|B) = .5238" --> BL["B and L: .4773 × .5238 = .2500"]
    B -- "P(M|B) = .3333" --> BM["B and M: .4773 × .3333 = .1591"]
    B -- "P(H|B) = .1429" --> BH["B and H: .4773 × .1429 = .0682"]
    S -- "P(L|S) = .1304" --> SL["S and L: .5227 × .1304 = .0682"]
    S -- "P(M|S) = .3913" --> SM["S and M: .5227 × .3913 = .2045"]
    S -- "P(H|S) = .4783" --> SH["S and H: .5227 × .4783 = .2500"]
```

**Check against the table:** $P(B \cap L) = 0.25$ should equal cell ÷ grand total: $11/44 = 0.25$. ✓ Path multiplication and the table agree.

**Check the leaves:** "there are six possible outcomes and the probability has to sum up to one" (00:10:40). $0.2500 + 0.1591 + 0.0682 + 0.0682 + 0.2045 + 0.2500 = 1.0000$. ✓

> [!warning] Audio slip
> The lecturer says "14 of them are low expense and 14 are high expense" (00:08:17), which is right, but doesn't mention the 16 medium funds. $14 + 16 + 14 = 44$.

## Common slips

> [!warning] Common slips
> - **Dividing a cell by the grand total when the question says "given" or "of the …".** That's a conditional: divide by the row or column total.
> - **Picking the wrong line for the condition.** "Given part time" means the part-time *row* (88); "given low engagement" means the low *column* (280).
> - **Forgetting the totals check.** Rows and columns must both add up to the grand total. If not, a count is wrong.
> - **Adding along a tree path.** Along a path you *multiply*; across the leaves you *add* (and the leaves add up to 1).
> - **Second-level branches that don't add up to 1.** The branches out of each node are conditional on that node, so they must add up to 1.

## Practice

Use the MBA table (Part 1) unless a question says otherwise. Try first, then click to reveal.

1. **Recall:** how many cells does the MBA table have, and what is it called?

> [!success]- Answer
> 3 rows × 3 columns = 9 cells; a $3 \times 3$ table.

2. **Check:** show that the row totals and the column totals both give 360.

> [!success]- Answer
> $235 + 88 + 37 = 360$ and $280 + 53 + 27 = 360$.

3. **Compute (marginal):** $P(M_1)$, the chance a graduate is full time.

> [!success]- Answer
> $235 / 360 = 0.6528$.

4. **Compute (joint):** $P(M_1 \cap E_1)$.

> [!success]- Answer
> $210 / 360 = 0.5833$, one cell ÷ grand total.

5. **Compute (conditional):** $P(E_1 \mid M_1)$, the share of full-time graduates with low engagement.

> [!success]- Answer
> $210 / 235 = 0.8936$. Restrict to the full-time row.

6. **Spot the slip:** "Given a graduate has low engagement, the chance they're part time is $64/88 = 0.7273$."

> [!success]- Answer
> The condition is low engagement, so use the low *column*: $64/280 = 0.2286$. $64/88$ is the reverse question, $P(E_1 \mid M_2)$.

7. **Classify:** marginal, joint or conditional? (a) $53/360$; (b) $16/37$; (c) $6/360$.

> [!success]- Answer
> (a) marginal (a column total ÷ grand total); (b) conditional, $P(E_2 \mid M_3)$ (a cell ÷ its row total); (c) joint, $P(M_3 \cap E_1)$ (a cell ÷ grand total).

8. **Explain why:** is engagement independent of program? Use $P(E_3)$ and $P(E_3 \mid M_3)$.

> [!success]- Answer
> $P(E_3) = 27/360 = 0.075$ but $P(E_3 \mid M_3) = 15/37 = 0.4054$. Knowing the program changes the probability, so they're dependent ([[24 Rules of probability]], Part 9).

9. **Compute (tree):** from the fund table, find $P(S \cap M)$ by multiplying along the tree, then check it against the table.

> [!success]- Answer
> $P(S) \times P(M \mid S) = 0.5227 \times 0.3913 = 0.2045$. Table: $9/44 = 0.2045$. ✓

10. **Explain why:** in a tree, why do the branches out of "Bond" add up to 1?

> [!success]- Answer
> They're conditional on Bond: every bond fund is low, medium or high, nothing else, so the three shares of the 21 bond funds cover all of them ($11 + 7 + 3 = 21$).

11. **Build a table:** 100 café customers. 60 come in the morning; 45 of the morning customers buy coffee; 15 of the afternoon customers buy coffee. Fill in the $2 \times 2$ table (morning/afternoon × coffee/no coffee) with totals, then find $P(\text{coffee})$ and $P(\text{coffee} \mid \text{afternoon})$.

> [!success]- Answer
> | | Coffee | No coffee | Total |
> |---|---|---|---|
> | Morning | 45 | 15 | 60 |
> | Afternoon | 15 | 25 | 40 |
> | Total | 60 | 40 | 100 |
>
> $P(\text{coffee}) = 60/100 = 0.6$. $P(\text{coffee} \mid \text{afternoon}) = 15/40 = 0.375$.

12. **Exam-style:** in the café table, are "coffee" and "morning" independent? Give a number that shows it.

> [!success]- Answer
> $P(\text{coffee} \mid \text{morning}) = 45/60 = 0.75$ but $P(\text{coffee}) = 0.6$, so no. Equivalently $P(\text{M}) \times P(\text{C}) = 0.6 \times 0.6 = 0.36 \ne 45/100 = 0.45$.

## Next

[[26 Bayes theorem and counting]]: turn $P(A \mid B)$ around into $P(B \mid A)$ with Bayes' theorem, the pregnancy-test and hospital examples, then counting with factorials, permutations and combinations. Lesson plan: [[27 Probability teaching prep]].
