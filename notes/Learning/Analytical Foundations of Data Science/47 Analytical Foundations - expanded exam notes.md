---
topic: "Analytical Foundations of Data Science | Expanded exam notes"
lecture: "BUCI091H7 recordings 1.1–5, statistics 1.1–4.3 and Revision Session EVENING; local practice questions"
aliases: [AFoDS expanded exam notes]
---

# 01 Contents

**Analytical Foundations of Data Science** · BUCI091H7

- [[#02 What is the question asking?]]

## Boolean logic

- [[#03 If, only one, neither and not both]]

- [[#04 Replace implication and XOR]]

- [[#05 Boolean laws and DNF]]

- [[#06 Truth tables and satisfying assignments]]

- [[#07 Four-variable truth table]]

- [[#08 From true rows to full DNF]]

## Number representation

- [[#09 Read a binary number]]

- [[#10 Write a whole number in binary]]

- [[#11 Carry and borrow by columns]]

- [[#12 Signed bits and negative numbers]]

- [[#13 Subtract and spot overflow]]

- [[#14 Binary fractions and mixed numbers]]

- [[#15 IEEE 754: understand the fields]]

- [[#16 IEEE 754: encode and decode]]

- [[#17 Special values and rounding]]

## Vectors and matrix products

- [[#18 Vectors, length and distance]]

- [[#19 Rank points by distance or angle]]

- [[#20 Addition, scaling, transpose and Ax]]

- [[#21 Matrix products by hand]]

- [[#22 Compare AB with BA]]

- [[#23 Mixed products and column multiplication]]

## Equations and inverses

- [[#24 Elimination and back substitution]]

- [[#25 Solve a three-equation system]]

- [[#26 Gauss–Jordan and free variables]]

- [[#27 Find an inverse]]

## Eigenvectors and powers

- [[#28 Eigenvalue or eigenvector]]

- [[#29 Row reduction for 4 and −4]]

- [[#30 Build P and D]]

- [[#31 Compute P inverse by hand]]

- [[#32 Matrix powers and rebuilding A]]

## Decompositions

- [[#33 Singular values and SVD]]

- [[#34 Singular vectors and compact SVD]]

- [[#35 Rebuild M and measure the error]]

- [[#36 Spectral form, compression and PCA]]

## Describing data

- [[#37 Data types and measurement levels]]

- [[#38 Graphs and frequency tables]]

- [[#39 Stem and leaf, graphs and scales]]

- [[#40 Price bands, counts and bin widths]]

- [[#41 Means, median, mode and growth]]

- [[#42 Spread, variance and z-scores]]

- [[#43 Quartiles, box plots and skew]]

## Probability

- [[#44 Probability: out of how many?]]

- [[#45 Count outcomes or use observations?]]

- [[#46 AND, OR, neither and odds]]

- [[#47 Given, both and independence]]

- [[#48 Read a two-way table]]

- [[#49 Complete a table from counts]]

- [[#50 Complete a table from a given probability]]

- [[#51 Build and read a probability tree]]

- [[#52 Bayes: reverse a probability]]

- [[#53 Bayes when no counts are given]]

- [[#54 Fraud alerts: reverse a probability]]

- [[#55 Counting: does order matter?]]

## Distributions

- [[#56 Which distribution do I need?]]

- [[#57 Exact chance or running total?]]

- [[#58 Mean and variance from chances]]

- [[#59 Binomial: what counts as success?]]

- [[#60 Exactly x or the expected count?]]

- [[#61 At least, at most and more than]]

- [[#62 Uniform: find the area]]

- [[#63 Normal curve: what does z mean?]]

- [[#64 Read z-tables and recover a score]]

- [[#65 Percentiles and middle areas]]

## Sampling and estimation

- [[#66 Population, sample and estimate]]

- [[#67 Standard deviation or standard error?]]

- [[#68 A 95% range for bottle fills]]

- [[#69 A 90% range for fuel economy]]

- [[#70 Bias, precision and sample size]]

## Tests and regression

- [[#71 Hypotheses, tails, errors and power]]

- [[#72 Test a mean, p-values and intervals]]

- [[#73 What changes the test decision?]]

- [[#74 Correlation and the t-test]]

- [[#75 Fit and interpret a regression line]]

- [[#76 Residuals and explained variation]]
---

# 02 What is the question asking?

Find the words on the left. The last column gives the printed page.

| If the question says… | Decide this first | Page |
|---|---|---|
| “Is it in DNF?” | Judge the original. For “convert”, replace arrows and XOR first. | 04–05 |
| “Satisfying assignments” | Read true rows. For full DNF write a group for each. | 06–08 |
| “Interpret these bits” | Unsigned or signed? Check the width before adding. | 09–13 |
| “Binary fraction” or “IEEE” | Split at the point. For IEEE, find the three fields. | 14–17 |
| “Nearest” or “smallest angle” | Length of the difference or angle between directions? | 19 |
| “Solve” or “find the inverse” | Constants or an identity matrix on the right? | 24–27 |
| “Eigenvectors”, “power” | Keep the multiplier for all vectors. Match columns to eigenvalues. | 28–32 |
| “SVD” or “spectral” | Which matrix form is requested? | 33–36 |
| “Average price” | Exact prices or bands? | 40–41 |
| “Or”, “both”, “given” | Overlap, joint share or a restricted group? | 46–48 |
| “Fill in the table” | Use counts first, then any conditional shares. | 49–50 |
| “Which source?” | Follow the paths to the known result. | 51–54 |
| “How many ways?” | Does swapping two choices change the outcome? | 55 |
| “Exactly”, “at least” | Is it a count? Does the boundary count too? | 56–61 |
| “Between”, “percentile” | Uniform or normal? Area or cut-off? | 62–65 |
| “Mean of a sample” | One reading or an average? Choose the right spread. | 66–70 |
| “Evidence of a change” | One tail or two? State the conclusion in words. | 71–73 |
| “Fit” or “relationship” | Strength, slope or variation explained? | 74–76 |

**Bring both pages of Commonly Used Formulas** (F1 and F2, Revision 01:27:01). It has selected normal cut-offs, not full z or t tables.

**Source key:** LA = linear algebra. Logic = 4.1–4.2. Numbers = Lecture 5. Stats includes the Sec recordings. Revision = evening session. Practice refers to the numbered note and question. Paper references use the extracts available in the course folder.

> [!warning] Where the recordings stop
> No worked method located for minimum-gate circuits or IEEE relative error (2024), or choosing a sample size to reject the null (2025 and 2026).
---

# 03 If, only one, neither and not both

**Logic 4.1 · 00:02:11, 00:06:14, 00:19:54–00:21:38 · Practice 11, Q9**

“If the queue is empty, the job fails.” What would prove that statement wrong? An empty queue **and** a job that does not fail. You only need to look for that one combination.

Let A mean “the queue is empty” and B mean “the job fails”. The sentence says $A\to B$. It does not claim that the queue actually is empty. Writing $A\land B$ would make both events compulsory.

| A | B | Did the condition apply? | $A\to B$ | $A\land B$ |
|---|---|---|---|---|
| 0 | 0 | No. Nothing was promised here. | 1 | 0 |
| 0 | 1 | No. B can still happen. | 1 | 0 |
| 1 | 0 | Yes. The promised result failed. | **0** | 0 |
| 1 | 1 | Yes. The result happened. | 1 | 1 |

**Filling a column?** Mark 1 on every row whose left side is 0. On the remaining rows, copy the right side. If a whole bracket sits on the left, use the result of that bracket.

## Is “or” allowed to include both?

**Logic 4.1 · 00:06:29 and 00:25:17–00:26:26.** OR accepts a pair of ones. Exclusive OR (XOR) accepts exactly one 1. In a truth table the rows 01 and 10 are the two true rows for XOR.

## Neither or not both?

**Logic 4.2 · 00:14:29 · Practice 11, Q8 and Practice 12, Q3**

| Words | Break open the bracket | Which inputs work? |
|---|---|---|
| Neither A nor B | $\neg(A\lor B)=\neg A\land\neg B$ | Only 00 |
| Not both A and B | $\neg(A\land B)=\neg A\lor\neg B$ | 00, 01, 10 |

> [!tip] Check the flip with one row
> At A = 1, B = 0, “not both” is true. “Neither” is false. If you negated both letters but kept the old operator, these answers swap. When the NOT crosses the bracket, **OR and AND swap too**.

**Turn to 04** to remove an arrow or XOR. For a complete truth table use 06–07.

> [!question] What makes an implication false?
> The whole left side is 1 and the whole right side is 0.
---

# 04 Replace implication and XOR

**Logic 4.1, 00:20:48 and 00:26:26; Logic 4.2, 00:07:41**

If you see an arrow, put your finger on the part to its **left**. Negate that entire part. Replace the arrow with OR. Copy the right side unchanged. P and Q below can each stand for a whole bracket.

| As written | Write instead | What has to be true? |
|---|---|---|
| $P\to Q$ | $\neg P\lor Q$ | P is false, or Q is true, or both. |
| $P\oplus Q$ | $(P\land\neg Q)\lor(\neg P\land Q)$ | Exactly one side is true. |

**Do not confuse the two.** When both inputs are 1, implication gives 1 and XOR gives 0. One such row proves two formulas differ (Logic 4.1, 00:21:39).

## The left side already has a NOT

**Practice paper, Logic Q4, expression γ · Logic 4.2, 00:07:26, 00:14:29, 00:32:12**

| What you do | What stays on the page |
|---|---|
| Copy the question. | $(\neg b\to\neg a)\lor\neg(c\lor d)$ |
| The left side is $\neg b$. Negate it as a unit. | $(\neg(\neg b)\lor\neg a)\lor\neg(c\lor d)$ |
| Cancel the two NOTs on b. | $(b\lor\neg a)\lor\neg(c\lor d)$ |
| Push the last NOT inside. OR becomes AND. | $b\lor\neg a\lor(\neg c\land\neg d)$ |

The NOT on a did not move. Only the left input of the arrow acquired a new NOT.

**Same question, expression β.** Its XOR has inputs $\neg b$ and $\neg d$. Preserve both NOTs when you substitute.

$$\neg b\oplus\neg d=(\neg b\land\neg\neg d)\lor(\neg\neg b\land\neg d)$$

After cancelling pairs and putting the rest of β back, you get $c\lor\neg b\lor(\neg b\land d)\lor(b\land\neg d)$.

## Does the NOT go on a or d?

**Practice paper, Logic Q4, expression α · Logic 4.1, 00:20:48**

For $a\to\neg d$, the left side is a. The right side is **already** $\neg d$. Copy that part exactly.

$$a\to\neg d=\neg a\lor\neg d$$

**Check only:** put $a=1,d=1$. The original is $1\to0$, which is false. The replacement gives $0\lor0$, also false. If you forget the NOT on a, you get $1\lor0$, the wrong answer.

**If the question says “is this DNF?”**, judge the original before you change it. For “convert” or “write in full”, go to 05.

> [!question] In a → ¬d, which letter gets a new NOT?
> Only a. Keep the existing NOT on d.
---

# 05 Boolean laws and DNF

**Logic 4.2 · 00:29:55–00:33:27; Revision · 00:06:11–00:07:07**

**Disjunctive normal form (DNF)** means OR between groups, AND inside each group. A letter or its negation is a **literal**. One literal can be a group on its own. One AND group counts too (Revision 00:08:23).

- $\neg A\lor(B\land C)$ qualifies. The NOT touches just A.
- $A\to(B\land C)$ does not. For **Practice 12, Q5**, replace the implication with $\neg A\lor(B\land C)$ (Logic 4.1, 00:20:48). Stop there for ordinary DNF.
- $\neg(A\land B)$ does not qualify as written. The NOT covers a bracket.

**Full DNF from a truth table** (Logic 4.2, 00:31:56). Take only the true rows. In each row write a letter for 1 and its negation for 0. Join the letters with AND. Join the rows with OR. The single true row on page 06 gives $X\land Y\land\neg Z$. Every variable appears.

## Simplify without a truth table

**Logic 4.2 · 00:02:42–00:07:41, 00:11:36–00:15:28**

| Look for | OR version | AND version |
|---|---|---|
| Annulment | $A\lor1=1$ | $A\land0=0$ |
| Identity | $A\lor0=A$ | $A\land1=A$ |
| Repetition (idempotent) | $A\lor A=A$ | $A\land A=A$ |
| Opposites | $A\lor\neg A=1$ | $A\land\neg A=0$ |
| Absorption | $A\lor(A\land B)=A$ | $A\land(A\lor B)=A$ |
| De Morgan | $\neg(A\lor B)=\neg A\land\neg B$ | $\neg(A\land B)=\neg A\lor\neg B$ |

You can reorder or regroup repeats of one operator. Two NOTs cancel: $\neg\neg A=A$. **For DNF use the first direction**, AND over OR (Logic 4.2, 00:32:12). Both identities are valid:

$$A\land(B\lor C)=(A\land B)\lor(A\land C)$$
$$A\lor(B\land C)=(A\lor B)\land(A\lor C)$$

**Practice 12, Q4 · Logic 4.2, 00:14:29–00:18:43**

| Move | Expression |
|---|---|
| Given | $\neg(A\lor\neg B)\lor\neg(\neg A\lor B)$ |
| Push both NOTs inside. Flip each inner OR. | $(\neg A\land\neg\neg B)\lor(\neg\neg A\land\neg B)$ |
| Cancel double negatives | $(\neg A\land B)\lor(A\land\neg B)$ |

This says exactly one is true. It is already DNF. Writing XOR instead would lose that form.

**Consistent?** Logic 4.2, 00:19:34. AND the complete formulas. Look for a true row. For $A\to B$ and $\neg B$ (Practice 12, Q8), $A=0,B=0$ works. One row is enough to prove consistency.

**Practice 12, Q11.** $(P\lor Q)\land R=(P\land R)\lor(Q\land R)$. Copy R into both groups. The outer operator is now OR, so stop.

> [!question] Does A AND NOT A count as DNF?
> Yes. Form and truth are different questions. No row makes it true.
---

# 06 Truth tables and satisfying assignments

**Decide what the last column must tell you.** For “find all”, keep every true row. For “equivalent”, compare the two answer columns. For “consistent”, look for at least one row where all the formulas hold.

**“If X happens, Y will happen.”** What would break that promise? X happens and Y does not. That is the only false row for an implication.

**Logic 4.1 · 00:02:11, 00:06:14, 00:13:21, 00:20:48, 00:26:26**

A **proposition** is a statement that can be true (1) or false (0). Give each simple statement a letter. Keep “not” outside the letter so that $X$ and $\neg X$ refer to the same statement.

| X | Y | NOT X | AND $X\land Y$ | OR $X\lor Y$ | XOR $X\oplus Y$ | $X\to Y$ |
|---|---|---|---|---|---|---|
| 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| 0 | 1 | 1 | 0 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 | 1 | 1 | **0** |
| 1 | 1 | 0 | 1 | 1 | **0** | 1 |

OR allows both. XOR means exactly one. To check **equivalence**, put the two formulas side by side and compare every row. One mismatch proves they differ. For example, $X\to Y$ agrees with $\neg X\lor Y$, including when both inputs are 0.

## Find every satisfying assignment

**Logic 4.1 · 00:22:33–00:23:31; Revision · 00:12:56–00:16:04 · Sample 1(b)**

Find when $(X\land Y)\land(X\oplus Z)\land(Z\to Y)$ is true.

1. Three variables give $2^3=8$ rows. Alternate Z every row, Y every two, X every four.
2. Give each bracket a column: A = X AND Y, B = X XOR Z, C = Z implies Y.
3. The last column needs **all three**. Copy the inputs from each row that ends in 1.

| X | Y | Z | A | B | C | A AND B AND C |
|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| 0 | 0 | 1 | 0 | 1 | 0 | 0 |
| 0 | 1 | 0 | 0 | 0 | 1 | 0 |
| 0 | 1 | 1 | 0 | 1 | 1 | 0 |
| 1 | 0 | 0 | 0 | 1 | 1 | 0 |
| 1 | 0 | 1 | 0 | 0 | 0 | 0 |
| **1** | **1** | **0** | **1** | **1** | **1** | **1** |
| 1 | 1 | 1 | 1 | 0 | 1 | 0 |

**Answer:** only $X=1, Y=1, Z=0$. On that row, Z is false, so the implication holds. The last row fails because XOR rules out two ones.

> [!question] X and Z are both 1. What is their XOR?
> 0. XOR needs different inputs.
---

# 07 Four-variable truth table

**Practice paper, Logic Q4 · Logic 4.1, 00:22:33–00:24:45; Logic 4.2, 00:31:56**

Start at the **right**. The last input d changes every row. Each move to the left doubles the block length: c changes every 2 rows, b every 4, a every 8. So row 5 starts 0100, not 0000.

| Column | Copy the question before filling the column |
|---|---|
| α | $a\lor c\lor(a\to\neg d)$ |
| β | $c\lor\neg b\lor(\neg b\oplus\neg d)$ |
| γ | $(\neg b\to\neg a)\lor\neg(c\lor d)$ |
| δ | $\alpha\land\beta\land\gamma$ |

The worksheet chooses the helper columns. The table below keeps just the four requested results. Use page 04 to unpack the brackets. Fill down one column before moving right.

```text
row    a b c d  │  α  β  γ  │  δ
────────────────┼───────────┼────
  1    0 0 0 0  │  1  1  1  │  1
  2    0 0 0 1  │  1  1  1  │  1
  3    0 0 1 0  │  1  1  1  │  1
  4    0 0 1 1  │  1  1  1  │  1
  5    0 1 0 0  │  1  1  1  │  1
  6    0 1 0 1  │  1  0  1  │  0
  7    0 1 1 0  │  1  1  1  │  1
  8    0 1 1 1  │  1  1  1  │  1
  9    1 0 0 0  │  1  1  1  │  1
 10    1 0 0 1  │  1  1  0  │  0
 11    1 0 1 0  │  1  1  0  │  0
 12    1 0 1 1  │  1  1  0  │  0
 13    1 1 0 0  │  1  1  1  │  1
 14    1 1 0 1  │  1  0  1  │  0
 15    1 1 1 0  │  1  1  1  │  1
 16    1 1 1 1  │  1  1  1  │  1
```

**Why does row 6 fail?** At 0101, c, NOT b and NOT d are all 0. The XOR is 0, so β is 0. That alone rules out the row.

**Full DNF:** keep every row with δ = 1. Write an unnegated letter for 1 and a negated one for 0. Row 5 gives $\neg a\land b\land\neg c\land\neg d$. Row 6 contributes nothing. Join the 11 surviving groups with OR. **See the next page for the complete expression.**

> [!question] Which letter changes every four rows?
> b. From the right the block lengths are 1, 2, 4, 8.
---

# 08 From true rows to full DNF

**Practice paper, Logic Q4(b) · Logic 4.2, 00:29:55–00:33:27**

The final column on the previous page is the one you need. Each 1 is a different way of making the answer true. Write **one group per 1**. Keep a, b, c, d in the same order as the table.

## Build one group without guessing the signs

Take row 5. You want this group to be true on **0100**. What would make each part true?

| Letter | Input | Copy or negate? | Write |
|---|---|---|---|
| a | 0 | Negate. NOT 0 gives 1. | $\neg a$ |
| b | 1 | Copy. It is already 1. | $b$ |
| c | 0 | Negate. | $\neg c$ |
| d | 0 | Negate. | $\neg d$ |

So row 5 contributes $\neg a\land b\land\neg c\land\neg d$. Join the four letters with **AND** because all four must match. Join groups with **OR** because any one matching row will do.

## The complete expression for δ

Read the lines as one expression. Each line follows the next true row on page 07. Rows ending in zero contribute nothing.

```text
δ = (¬a ∧ ¬b ∧ ¬c ∧ ¬d)
  ∨ (¬a ∧ ¬b ∧ ¬c ∧  d)
  ∨ (¬a ∧ ¬b ∧  c ∧ ¬d)
  ∨ (¬a ∧ ¬b ∧  c ∧  d)
  ∨ (¬a ∧  b ∧ ¬c ∧ ¬d)
  ∨ (¬a ∧  b ∧  c ∧ ¬d)
  ∨ (¬a ∧  b ∧  c ∧  d)
  ∨ ( a ∧ ¬b ∧ ¬c ∧ ¬d)
  ∨ ( a ∧  b ∧ ¬c ∧ ¬d)
  ∨ ( a ∧  b ∧  c ∧ ¬d)
  ∨ ( a ∧  b ∧  c ∧  d)
```

**Check only:** count 11 groups. Each contains all four letters, and each group has a different pattern of NOTs. A group with only three letters would leave one variable free.

> [!question] Why is there no group for 0101?
> That row ends in 0. The full DNF lists only the rows that make δ true.
---

# 09 Read a binary number

**Numbers Part 1 · 00:02:26–00:04:24, 00:09:58–00:12:00 · Practice 15, Q2**

What does the 2 in 257 stand for? It means **two hundreds**. You know this because of where it sits. The same idea works when the only digits available are 0 and 1.

| The lecturer’s decimal example | Hundreds | Tens | Ones |
|---|---|---|---|
| Digit | 2 | 5 | 7 |
| Contribution | 200 | 50 | 7 |

Read from the right. The first place is worth 1. In decimal, each move left multiplies by 10. In **binary**, each move left multiplies by **2**. One binary digit is a **bit**.

## Read 10110 as an unsigned number

Unsigned means there is no minus sign to decode. First write 1 above the rightmost digit. Go left, doubling each time. A **1** tells you to include the value above it. A **0** tells you to skip it.

| Place value | 16 | 8 | 4 | 2 | 1 |
|---|---|---|---|---|---|
| Bit | 1 | 0 | 1 | 1 | 0 |
| What to add | 16 | 0 | 4 | 2 | 0 |

**Answer:** $10110_2=16+4+2=22$. The small 2 names the number system. It is not a multiplier.

## What if the headings are powers?

**Numbers Part 1, 00:02:26–00:04:24 · Practice 15, Q1 and Q5.** Start with $2^0=1$. Moving one place left doubles it. Count **moves**, not digits.

```text
Power       2⁵    2⁴    2³    2²    2¹    2⁰
Value       32    16     8     4     2     1
Number       1     0     0     0     0     0
```

There are six digits but only five moves from the ones place. So $100000_2$ is **32**, not 64. Going right from the ones place halves the value instead. For the first four places after the point, see page 14.

**Before doing any arithmetic**, check the question for “signed”, “two’s complement” or “IEEE 754”. Those words change how to read the bits.

> [!question] What does the first 1 in 10110 contribute?
> 16. The two other ones contribute 4 and 2.
---

# 10 Write a whole number in binary

**Numbers Part 1 · 00:13:52–00:16:21 · Practice 15, Q3**

Write 13 in binary. Instead of guessing which columns to fill, ask **“How many pairs can I make, and is one left over?”**

The number of pairs is the **quotient**. The leftover is the **remainder**. With pairs, the only possible leftovers are 0 and 1. Those are exactly the digits we need.

## Keep the leftover. Divide the number of pairs again.

| Start | How many pairs? | Check the split | Bit to keep |
|---|---|---|---|
| 13 | 6 | $2(6)+1=13$ | 1 |
| 6 | 3 | $2(3)+0=6$ | 0 |
| 3 | 1 | $2(1)+1=3$ | 1 |
| 1 | 0 | $2(0)+1=1$ | 1 |

Stop when there are **zero pairs**, not when the leftover is zero. Otherwise you would have stopped at 6.

```text
Step that gave the bit      4th   3rd   2nd   1st
Place                         8     4     2     1
Bit                           1     1     0     1
```

Read the last column of the table **upwards**: $13=1101_2$. Why upwards? The very first leftover was a single unit, so it must sit on the right. The next leftover is a pair, worth 2.

**Check only · Numbers Part 1, 00:11:22.** Read the bits back: $8+4+0+1=13$.

## How many bits are available?

**Numbers Part 1, 00:07:21–00:09:58 · Practice 15, Q4.** Four switches with two choices each give $2(2)(2)(2)=16$ patterns. The number of positions is the **width**.

| Four unsigned bits | Pattern | Value |
|---|---|---|
| Smallest | 0000 | 0 |
| Largest | 1111 | $8+4+2+1=15$ |

Zero uses one pattern. With n unsigned bits, there are $2^n$ patterns and the largest value is $2^n-1$. 13 fits. The 22 on page 09 needs five unsigned bits.

> [!question] If you divide 6 by 2 and get remainder 0, what happens next?
> Write 0 for that place. Divide the quotient, 3, by 2 next.
---

# 11 Carry and borrow by columns

**Numbers Part 1 · 00:18:09–00:20:49 · Practice 15, Q6**

In the ones column, two ones are worth one two. Write 0 in the ones place and carry 1 into the twos place. The value has not disappeared. It moved to the next column.

```text
          0 1 1 1       7
        + 0 0 0 1       1
          ───────
          1 0 0 0       8   (unsigned)
```

| Start on the right | Top + bottom + carry in | Write here | Send left |
|---|---|---|---|
| Ones | $1+1+0=2$ | 0 | 1 |
| Twos | $1+0+1=2$ | 0 | 1 |
| Fours | $1+0+1=2$ | 0 | 1 |
| Eights | $0+0+1=1$ | 1 | 0 |

If the total is **3**, that is one pair and one left over. Write 1 and carry 1. Keep all four columns when the question fixes the width.

## Borrow through several zeros

**Numbers Part 1, 00:20:49 · Lecture subtraction, 8 minus 5**

```text
Place value              8   4   2   1
Start                    1   0   0   0
Lend the eight           0   2   0   0
Pass on one four         0   1   2   0
Pass on one two          0   1   1   2
Subtract                 0   1   0   1
                         -------------
Answer                   0   0   1   1
```

The temporary 2s are working marks, not bits.

One eight becomes two fours. Pass one four on as two twos, then one two as two ones. **Check only:** the working row is still worth $4+2+2=8$. After subtraction it is worth $2+1=3$.

## Borrow from the next column only

**Numbers Part 1, 00:20:49 · 2026 question.** For unsigned $1101_2-0011_2$, the ones cancel. In the twos column, 0 cannot pay 1. Borrow one four. It becomes two twos.

```text
Place              8   4   2   1
After the loan     1   0   2   1
Subtract           0   0   1   1
                   ─────────────
Answer             1   0   1   0     = 10
```

> [!question] Why is there a zero in the fours column of the last answer?
> That four was already exchanged for two twos. Do not spend it twice.
---

# 12 Signed bits and negative numbers

**Numbers Part 2 · 00:00:16–00:10:22 · Practice 16, Q1**

What does `1110` mean? You need the **encoding** first. Unsigned, it is $8+4+2=14$. In four-bit two’s complement it means $-2$.

| Representation | How negatives work | Zero in four bits |
|---|---|---|
| Sign and magnitude | First bit gives the sign; read the rest as size | `0000` and `1000` |
| Ones’ complement | Flip every bit | `0000` and `1111` |
| Two’s complement | Flip every bit and add 1, keeping the width | `0000` only |

For **two’s complement**, a leading 0 means read normally. With a leading 1, recover the size first, then put the minus sign back.

```text
                            Practice 16 Q1    Sample 1(c), last bits
Given                           1110             111…1101
Flip                            0001             000…0010
Add one                       + 0001           + 000…0001
Size                            0010             000…0011
Signed answer                     −2                   −3
```

## Write −3 instead of reading it

**Numbers Part 2, 00:05:55–00:08:42 · Practice 16, Q3.** The question says **four bits, two’s complement**. Put positive 3 into all four places first. A flip changes every 0 to 1 and every 1 to 0.

```text
Positive 3          0 0 1 1
Flip all four       1 1 0 0
Add one           + 0 0 0 1
                    ───────
Negative 3          1 1 0 1
```

**Check only:** flip 1101 back to 0010 and add 1. That gives 0011, the size 3. The original leading 1 told us to give it a minus sign.

## Where does the range end?

**Numbers Part 2, 00:07:30–00:10:22 · Practice 16, Q2.** In four-bit two’s complement, eight patterns start with 0. They cover 0 to 7. Eight start with 1. They cover −8 to −1.

| Width | Negative end | Positive end |
|---|---|---|
| 4 bits | 1000 means −8 | 0111 means 7 |
| 5 bits | 10000 means −16 | 01111 means 15 |

Zero uses one of the non-negative patterns. That is why there is one more negative number than positive number. For n bits the range is $-2^{n-1}$ to $2^{n-1}-1$.

> [!question] If the question says ones’ complement, do you add 1 after flipping?
> No. Flipping alone gives the opposite in ones’ complement. The extra 1 belongs to two’s complement.
---

# 13 Subtract and spot overflow

**Numbers Part 2 · 00:05:55–00:10:22 · Practice 16, Q4**

For $6-3$, which number must change sign? Keep 6. Replace the **3** with −3. The previous page shows how 0011 becomes 1101. Now add them in four bits.

```text
                       0 1 1 0       6
                     + 1 1 0 1      −3
                     ─────────
 Extra carry   →   1 │ 0 0 1 1
                     │ └─────┘
                       keep 4
```

| From right to left | Total including incoming carry | Write | Carry |
|---|---|---|---|
| First | $0+1=1$ | 1 | 0 |
| Second | $1+0=1$ | 1 | 0 |
| Third | $1+1=2$ | 0 | 1 |
| Last | $0+1+1=2$ | 0 | 1 |

Keep **0011**, which is 3. That is the correct signed answer. The carry out did not make the answer wrong.

## Does the true answer fit the agreed width?

**Numbers Part 2, 00:10:54–00:13:38 · Practice 16, Q5–6.** A **carry** is a bit passed to the left. **Overflow** means the mathematical answer is outside the range. Four-bit two’s complement only holds −8 through 7.

| Four-bit sum | True result | Stored result | Signed overflow? |
|---|---|---|---|
| 0010 + 1110 | $2+(-2)=0$ | 0000, carry out 1 | No. Zero fits. |
| 0111 + 0001 | $7+1=8$ | 1000 means −8 | Yes. 8 is too large. |
| 0101 + 0100 | $5+4=9$ | 1001 means −7 | Yes. 9 is too large. |

**Why does 1000 sometimes mean 8?** On page 11 the question was unsigned. Here it is signed. The addition is the same, but the allowed values differ.

For signed addition, two non-negative inputs producing a negative result, or two negative inputs producing a non-negative result, signal overflow.

> [!question] Can you decide signed overflow just by looking for a fifth bit?
> No. The first example carries out and fits. The second has no carry out and fails.
---

# 14 Binary fractions and mixed numbers

**Numbers Part 2 · 00:13:46–00:16:09 · Practice 16, Q7**

What comes immediately to the right of the ones column? Each step right halves the value. Half of 1 is $1/2$. Half of that is $1/4$. The fourth place is $2^{-4}=1/16$. The dot marks the boundary; it does not use a bit.

| Place | 2 | 1 | Point | 1/2 | 1/4 | 1/8 | 1/16 |
|---|---|---|---|---|---|---|---|
| Practice | 1 | 0 | . | 1 | 0 | 1 | |
| Take | 2 | 0 | | 0.5 | 0 | 0.125 | |
| 2025 fraction | | | . | 1 | 0 | 0 | 1 |

**Practice:** $10.101_2=2+0.5+0.125=2.625$.

**2025 question:** the full number is $1001.1001_2$. Write the left half as $8+0+0+1=9$. The fractional half is $1/2+1/16=0.5625$. Add them: **9.5625**.

## Go the other way: what do I do with 0.375?

**Numbers Part 2, 00:16:09–00:18:04 · Practice 16, Q8–10.** Doubling moves the first fractional bit into the ones place, where you can read it. Record it, then keep only the part after the point for the next row.

## Convert 6.375 to binary

**Numbers Part 1, 00:13:52 and Part 2, 00:17:43 · Practice 16, Q9.** Split at the point. For 6, keep the remainder and divide the quotient again. For 0.375, keep the whole bit and double the remaining fraction.

| Whole part: divide | Remainder | Fractional part: double | Whole bit |
|---|---|---|---|
| $6=2(3)+0$ | 0 | $0.375(2)=0.75$ | 0 |
| $3=2(1)+1$ | 1 | $0.75(2)=1.5$ | 1 |
| $1=2(0)+1$ | 1 | $0.5(2)=1$ | 1 |
| Read **up** | **110** | Read **down** | **011** |

**Answer: $110.011_2$.** The first whole-number remainder belongs in the ones place next to the point. The first fractional bit goes just to the right of the point.

**Check only:** $4+2+1/4+1/8=6.375$. A zero in the first fractional place matters. Without it the other bits would be worth twice as much.

> [!question] When you double 0.75 and get 1.5, what goes into the next row?
> Record 1 as a bit. Only 0.5 is doubled in the next row.
---

# 15 IEEE 754: understand the fields

**Numbers Part 3 · 00:00:00–00:04:55 · Practice 17, Q1–2**

Instead of fixing the point in one position, store the digits and a separate instruction telling you where the point belongs. This is **floating point**. For an ordinary, non-zero normal number, start by moving the point until there is just one 1 to its left. That is **normalising**.

## Which way did you move the point?

| Start | Movement to reach the normal form | What undoes that movement? |
|---|---|---|
| $101.1_2$ | Two places left: $1.011_2$ | Multiply by $2^2$. Exponent +2. |
| $0.11_2$ | One place right: $1.1_2$ | Multiply by $2^{-1}$. Exponent −1. |

The **exponent** records how to get back. For the first row, $1.011_2$ becomes $10.11_2$, then $101.1_2$. That is why the exponent is positive when you moved left to normalise.

## What actually gets written into 32 bits?

**Numbers Part 3, 00:02:45–00:05:49.** Single precision is also called binary32. Draw two dividing lines before doing any conversion.

![[afods-ieee.svg|530]]

| Field | How wide? | What belongs there? |
|---|---|---|
| Sign | 1 bit | 0 for positive, 1 for negative. |
| Stored exponent E | 8 bits | Add 127 to the actual exponent e. Write that result in unsigned binary. |
| Fraction | 23 bits | Copy the digits after the normalised point. For an exact short fraction fill the rest with zeros. |

Why leave out the first 1? In this normal form, it is always there. You put it back when reading. The 127 adjustment is called the **bias**. To undo it, subtract 127.

> [!warning] Which bias?
> Revision 01:36:18 says 128. Numbers Part 3, 00:04:08 and the 2026 question hint use **127** for single precision. This guide uses 127. Special exponent patterns are on page 17.

> [!question] In 1.011 with exponent 2, does the fraction start 1011 or 011?
> 011. Only copy the bits after the point.
---

# 16 IEEE 754: encode and decode

**Numbers Part 3 · 00:04:08–00:07:41; Part 2, 00:16:09**

## Encode −0.75

**Numbers Part 2 · 00:16:09; Part 3 · 00:06:13–00:07:41**

| Field | Working | Write |
|---|---|---|
| Sign | Negative | `1` |
| Size | $0.75\times2=1.5$, then $0.5\times2=1$ | $0.11_2$ |
| Normalise | $0.11_2=1.1_2\times2^{-1}$ | $e=-1$ |
| Stored exponent | $-1+127=126=64+32+16+8+4+2$ | `01111110` |
| Fraction | Keep only what follows the point in $1.1_2$ | 1 then 22 zeros |

```text
1 | 01111110 | 10000000000000000000000
```

**How did 126 become eight bits?** Use the places from page 09. It has no 128 and no 1. Fill each place between them.

```text
Place      128  64  32  16   8   4   2   1
Bit          0   1   1   1   1   1   1   0
```

## Now read a stored number

**Numbers Part 3, 00:04:55–00:05:49 · Practice 17, Q3.** Start with the actual fields below. Read the exponent before restoring the hidden 1. An exponent of all zeros or all ones needs page 17 instead.

```text
0 | 10000000 | 10000000000000000000000
```

| Question | Calculation or decision |
|---|---|
| Negative? | No. The sign bit is 0. |
| What is stored? | Only the 128 place is on, so $E=128$. |
| What is the real exponent? | $128-127=1$. |
| What digits do I restore? | Fraction starts 100… so the number starts $1.1_2$. |
| Where does the point go? | $1.1_2\times2^1=11_2$. |
| Write the answer in decimal. | $2+1=3$. |

**Another decode · Numbers Part 3, 00:04:55.** In `1 | 10000001 | 010…0` the sign is negative and $E=128+1=129$. So $e=2$. Restore the 1 and move the point twice: $1.01_2$ becomes $101_2$. Apply the sign last: **−5**.

> [!question] For a stored exponent of 128, what power of two do you use?
> The actual exponent is 128 minus 127, so multiply by 2 to the power 1.
---

# 17 Special values and rounding

**Numbers Part 3 · 00:07:49–00:11:34 · Practice 17, Q5–6**

Before restoring a leading 1, inspect the **eight exponent bits**. When they are all the same, look at the fraction next.

| Exponent | Fraction bits | Meaning |
|---|---|---|
| 00000000 | All zero | Zero. The sign bit distinguishes +0 and −0. |
| 00000000 | At least one 1 | A very small number called a subnormal. No hidden 1. |
| 11111111 | All zero | Infinity. Sign 1 means negative infinity. |
| 11111111 | At least one 1 | NaN, meaning “not a number”. |
| Any other pattern | Any | Ordinary normal number. Use page 16. |

## What if the fraction keeps repeating?

**Sample 1(d) · Revision 01:33:17–01:34:08, 01:39:16; Numbers Part 3, 00:04:08, 00:11:34**

Double $1/7$ to get $2/7$, then $4/7$, then $8/7$. Write 0, 0, 1. The remainder is $1/7$ again. So $0.001001\ldots_2=1.001001\ldots_2\times2^{-3}$. The first 23 stored fraction bits end in `100`. The discarded part starts `1001…`, so rounding to the **nearest** stored value means rounding up. Other modes exist (Part 3, 00:12:41).

```text
0 | 01111100 | 00100100100100100100101
```

**Check the fields:** $-3+127=124=64+32+16+8+4$. The discarded part starts with a 1 **and contains another 1 later**. That puts it past halfway. The last three kept bits change from 100 to 101.

## Why might a calculation that should give zero leave a tiny result?

**Numbers Part 1, 00:00:00; Part 3, 00:12:41–00:15:35 · Practice 17, Q7–10.** The lecture starts with $101.1-101.2+0.1$. On paper the first subtraction gives −0.1. Adding 0.1 gives zero.

In binary some fractions repeat. With a fixed number of bits the stored inputs can differ slightly from the intended values. When almost equal numbers are subtracted, the difference can be small enough for those errors to matter a lot. This is **cancellation**.

**Recording limit:** I found no worked procedure for the 2024 relative-error calculation. Explaining cancellation does not answer that calculation.

> [!question] The exponent is all ones. Is that enough to write infinity?
> No. The fraction must be all zeros. A non-zero fraction means NaN.
---

# 18 Vectors, length and distance

**LA 1.1 · 00:00:43–00:06:38; LA 1.2 · 00:00:36**

A vector is an ordered list. The entries could describe one object in a dataset. In a picture, $(6,4)$ can mean a point or the instruction “go 6 right and 4 up”. A **unit vector** has length 1. A **standard** one moves one step along one axis. In two dimensions these are $(1,0)$ and $(0,1)$.

## Which way does the arrow go?

**LA 1.1 · 00:06:38, 00:08:38, 00:13:32; LA 1.2 · 00:03:44–00:10:31**

Take $a=(6,4)$ and $b=(4,-2)$ from the geometry recording. Keep the coordinates in the same order.

| Asked for | First coordinate | Second coordinate | Picture |
|---|---|---|---|
| $a+b$ | $6+4=10$ | $4+(-2)=2$ | Start b at the tip of a |
| $a-b$ | $6-4=2$ | $4-(-2)=6$ | Arrow **from b to a** |
| $-a$ | $-6$ | $-4$ | Same length, opposite direction |
| $a+(-a)$ | 0 | 0 | Back to the start |

Scale a vector by multiplying **each** entry. A negative scale reverses direction. Practice 02, Q9: multiplying by $-0.75$ reverses the arrow and leaves three quarters of its length.

## How far apart? Which angle?

**LA 1.1 · 00:17:06; LA 1.2 · 00:10:31, 00:18:14, 00:21:57, 00:24:27**

1. **Dot product:** multiply matching entries, then add. $a\cdot b=6(4)+4(-2)=16$. You get one number. The two lists must have the same length.
2. **Length:** take the square root of the vector dotted with itself. $\lVert a\rVert=\sqrt{36+16}=\sqrt{52}$.
3. **Distance:** find the arrow between the points first. Its length is $\lVert a-b\rVert=\sqrt{2^2+6^2}=\sqrt{40}$.

For non-zero vectors, a positive dot product means an angle below 90°, zero means 90° (**orthogonal**), negative means above 90°. For a line through the origin perpendicular to the fixed arrow, positive means the arrow’s side, negative the opposite side, zero on the line.

**LA 1.1, 00:18:05–00:20:12.** Pull a multiplier outside: $(ka)\cdot b=k(a\cdot b)$. For a sum, dot each part: $a\cdot(b+c)=a\cdot b+a\cdot c$.

**Practice 02, Q6:** a new pair has dot product 12 and lengths 4 and 6. For the angle, take inverse cosine in degree mode (LA 1.2, 00:22:09).

$$\cos\theta=\frac{a\cdot b}{\lVert a\rVert\lVert b\rVert}=\frac{12}{4\times6}=0.5,\qquad \theta=60^\circ.$$

> [!tip] Distance and angle answer different questions
> For distance, subtract first. For angle, dot the two original vectors. To give a non-zero arrow length 1, divide each entry by its length (LA 1.2, 00:15:14).

> [!question] What is the arrow from b to a?
> a minus b. The destination goes first.
---

# 19 Rank points by distance or angle

**Practice paper, vectors Task 1 · LA 1.2, 00:10:31, 00:18:14 and 00:22:38**

The given point $o=(-3,5,8,6)$ is not the zero vector. Start with $p_1=(-3,-1,7,-9)$. We need two rankings. **Closest** asks how long the arrow between them is. **Smallest angle** asks how closely their directions match.

| Column | First | Second | Third | Fourth | Sum |
|---|---|---|---|---|---|
| $p_1-o$ | 0 | −6 | −1 | −15 | |
| Square the differences | 0 | 36 | 1 | 225 | **262** |
| Multiply matching entries of o and $p_1$ | 9 | −5 | 56 | −54 | **6** |
| Square o | 9 | 25 | 64 | 36 | **134** |
| Square $p_1$ | 9 | 1 | 49 | 81 | **140** |

**Distance:** take the square root of 262, about 16.19. **Angle:** multiply the two lengths before dividing. The bottom line is one number.

$$\cos\theta=\frac{6}{\sqrt{134}\times\sqrt{140}}\approx0.04381$$

Use inverse cosine in degrees, keeping the unrounded value: **87.49°**. A positive dot product should give an angle below 90°. That is a check, not another calculation.

## Use the same starting point for every row

| Point | Coordinates | Distance | Dot with o | Angle |
|---|---|---|---|---|
| $p_1$ | (-3, -1, 7, -9) | 16.19 | 6 | 87.49° |
| $p_2$ | (4, -3, -1, -6) | 18.38 | -71 | 141.16° |
| $p_3$ | (-4, 9, -5, 5) | 13.67 | 47 | 70.43° |
| $p_4$ | (4, 2, 6, -9) | 16.94 | -8 | 93.38° |
| $p_5$ | (-7, 1, 5, -2) | 10.25 | 54 | 58.34° |
| $p_6$ | (-9, 8, 0, -9) | 18.28 | 13 | 85.72° |

**Closest first:** 5, 3, 1, 4, 6, 2. **Smallest angle first:** 5, 3, 6, 1, 4, 2. These are point labels. The lists need not match.

> [!warning] Keep the minus inside the square
> $(-9)^2=(-9)(-9)=81$. In the dot product you multiply two different entries, so $6(-9)=-54$. In the length you multiply −9 by itself.

> [!question] Where do the two lengths go?
> Multiply them together, then divide the dot product by that product.
---

# 20 Addition, scaling, transpose and Ax

**LA 1.3 · 00:01:56–00:10:39**

Read $m\times n$ as **rows first, columns second**. The entry $a_{ij}$ is in row $i$, column $j$. For addition or subtraction you need exactly the same shape. A scalar is one number multiplying the entire matrix.

## Work out 2A − B

**Worksheet matrix addition and scaling · LA 1.3, 00:08:03**

```text
    A             B             2A           2A − B
[ 3  −1 ]     [  1   4 ]     [ 6  −2 ]     [ 5  −6 ]
[ 0   2 ]     [ −2   5 ]     [ 0   4 ]     [ 2  −1 ]
```

First double *all four* entries of A. Then work by position. Bottom left is $0-(-2)=2$. The minus in front of B belongs to the whole matrix.

## Multiply a matrix by a vector

**Worksheet matrix times vector · LA 1.3, 00:10:49–00:18:51**

Put the input above the answer. Each row uses the same input. A $3\times2$ matrix takes two entries in and gives three back.

```text
                [ 4 ]
                [ 2 ]
              ────────
   [ 2   1 ]    [10 ]    2×4 +   1 ×2 = 10
   [ 0   3 ]    [ 6 ]    0×4 +   3 ×2 =  6
   [ 1  −1 ]    [ 2 ]    1×4 + (−1)×2 =  2
```

**What does the matrix do to space?** LA 1.3, 00:22:31–00:24:46. Put in $(1,0)$: you get the first column, $(2,0,1)$. Put in $(0,1)$: you get the second, $(1,3,-1)$. Those two arrows tell you where the original axes go. The **identity** matrix leaves every input where it was (00:19:46).

## Transpose means turn rows into columns

**LA 3.1 · 00:03:09–00:06:19 · Practice 07, Q2**

```text
    A (2 × 3)              Aᵀ (3 × 2)
  [ 1  2  3 ]              [ 1  4 ]
  [ 4  5  6 ]              [ 2  5 ]
                           [ 3  6 ]
```

The first **row** 1, 2, 3 becomes the first **column**. A transpose changes where the entries sit. It does not, in general, undo a transformation.

> [!question] What does the second row of Ax give?
> The second output entry. Here it is 0 × 4 + 3 × 2 = 6.
---

# 21 Matrix products by hand

**LA 3.1 · 00:06:19–00:12:05 · Practice 07, Q1**

Can you pair every number in a row on the left with a number in a column on the right? That is why the **inside** sizes must agree. The outside sizes tell you how much paper to leave for the answer.

```text
 A       B        AB                 B       A
2 × 3   3 × 4    2 × 4              3 × 4   2 × 3    impossible
    └───┘                               └───┘
    3 = 3                               4 ≠ 2
```

## The paper layout

**LA 3.1 · 00:12:12–00:15:31 · Lecture product**

Write B above and to the right of A. Leave a gap below B. Put your finger on a row of A, then follow one column of B down to the gap.

```text
                               B
                        [ 1   2    7 ]
                        [ 0   1   −3 ]
                        [ 4  −2    1 ]
                        [ 0   0    1 ]
                        ──────────────
     [ −2   0   1   0 ] [  2  −6  −13 ]
 A   [  1   3  −2   5 ] [ −7   9    1 ]  AB
     [  2   4   0  −1 ] [  2   8    1 ]
```

| Entry | Keep the row still. Move across the columns. | Result |
|---|---|---|
| Top left | $(-2)(1)+0(0)+1(4)+0(0)$ | 2 |
| Top middle | $(-2)(2)+0(1)+1(-2)+0(0)$ | −6 |
| Top right | $(-2)(7)+0(-3)+1(1)+0(1)$ | −13 |
| Next row, first column | $1(1)+3(0)+(-2)(4)+5(0)$ | −7 |

**Try the centre cell.** Row 2 points to (1, 3, −2, 5). Column 2 points to (2, 1, −2, 0). Pair them before adding.

| Position | First | Second | Third | Fourth |
|---|---|---|---|---|
| Multiply | $1(2)$ | $3(1)$ | $(-2)(-2)$ | $5(0)$ |
| Contribution | 2 | 3 | **4** | 0 |

The centre is $2+3+4+0=9$. The third contribution must be positive.

> [!question] What decides the size of AB?
> The rows of A and columns of B, after the inside sizes match.
---

# 22 Compare AB with BA

**LA 3.1 · 00:06:19–00:15:35 · Practice 07, Q3**

Suppose both products fit. Does that mean AB and BA give the same answer? Keep the numbers the same and switch only **which matrix sits on top**.

## First AB

```text
                       B
                    [ 0  1 ]
                    [ 1  0 ]
                    ────────
         [ 1  2 ]   [ 2  1 ]
    A    [ 3  4 ]   [ 4  3 ]   AB
```

| Take this row | Under the first column | Under the second column |
|---|---|---|
| (1, 2) | $1(0)+2(1)=2$ | $1(1)+2(0)=1$ |
| (3, 4) | $3(0)+4(1)=4$ | $3(1)+4(0)=3$ |

The first column of B picks out the second entry in each row. On the right, this B swaps the **columns** of A.

## Now BA

```text
                       A
                    [ 1  2 ]
                    [ 3  4 ]
                    ────────
         [ 0  1 ]   [ 3  4 ]
    B    [ 1  0 ]   [ 1  2 ]   BA
```

The first row of B picks out the bottom row of A. On the left, this B swaps the **rows**. Top left is now $0(1)+1(3)=3$. The two products already disagree there.

**For a chain**, keep the order. You can regroup $(AB)C=A(BC)$. For $A(Bx)$, apply B to x first. A row times a column gives a single entry. A column times a row gives a whole matrix (see the SVD reconstruction).

**Transpose the whole product?** LA 3.3, 00:12:24. This is where the order really does reverse: $(AB)^T=B^TA^T$.

> [!question] Where should the second matrix go on your paper?
> Above the answer, to the right of the first matrix. Leave a gap big enough for the output.
---

# 23 Mixed products and column multiplication

**Revision 00:23:52–00:26:43 · Sample 2(a)ii**

## Do I add the extra vector first?

For $Ax+b$ the matrix takes three numbers in and produces two. The extra vector has two entries. It belongs with the **output**. Keep it outside the dot products.

```text
                       x
                    [ −3 ]
                    [ −1 ]
                    [  3 ]
                    ──────
     [  3   3  −3 ] [ −21 ]       [ 1 ]       [ −20 ]
     [ −2   2  −3 ] [  −5 ]   +   [ 0 ]   =   [  −5 ]
                        Ax           b           Ax + b
```

Top row: $3(-3)+3(-1)+(-3)(3)=-21$. Bottom row: $(-2)(-3)+2(-1)+(-3)(3)=6-2-9=-5$. The first multiplication on the bottom row gives **positive** 6.

## When the question asks about columns

**LA 1.3, 00:24:46–00:27:30 · Worksheet matrix times vector**

The input $(4,2)$ means take four copies of column 1 and two copies of column 2. The result is the same as the row method on page 20.

```text
     [ 2 ]       [  1 ]      [ 8 ]     [  2 ]     [ 10 ]
 4 × [ 0 ] + 2 × [  3 ]  =   [ 0 ]  +  [  6 ]  =  [  6 ]
     [ 1 ]       [ −1 ]      [ 4 ]     [ −2 ]     [  2 ]
```

## What if the first input is negative?

**LA 1.3, 00:24:46–00:27:30 · Back to Sample 2(a)ii above.** Read −3, −1 and 3 as the number of copies of each column. Keep the minus with the multiplier.

```text
     Column 1          Column 2       Column 3
       [  3 ]           [ 3 ]          [ −3 ]
  −3 × [ −2 ]    −1 ×  [ 2 ]     3 ×  [ −3 ]

       [ −9 ]           [ −3 ]         [ −9 ]   [ −21 ]
       [  6 ]      +    [ −2 ]    +    [ −9 ] = [  −5 ]
```

This is still just $Ax$. Now add 1 to the top entry and 0 to the bottom entry. **Answer: (−20, −5)**. Use whichever of the two layouts the question requests.

> [!question] Why can’t I add the extra vector to x first?
> x has three entries. The extra vector has two, just like Ax.
---

# 24 Elimination and back substitution

**LA 2.1 · 00:03:05–00:10:35**

One equation is one condition. A **solution of a system** is a single choice of values that meets every condition at once. Keep one column per unknown. If a letter is missing, its number is 0. If the term is $-x_2$, write −1.

## Eliminate one unknown

**LA 2.1 · 00:21:39–00:26:58 · Practice 04, Q3**

Solve $x_1+2x_2=2$ and $x_1-3x_2=6$. Both rows have one $x_1$. Subtract the first equation from the second to make that column zero. Do the same thing on the right of the equals sign.

| Row | Number of $x_1$ | Number of $x_2$ | Right side |
|---|---|---|---|
| Second | 1 | −3 | 6 |
| Subtract first | 1 | 2 | 2 |
| Difference | $1-1=0$ | $-3-2=-5$ | $6-2=4$ |

From $-5x_2=4$, divide both sides by **−5**: $x_2=4/(-5)=-4/5$. Now $x_1+2(-4/5)=2$, so $x_1=2+8/5=18/5$. **Answer: $x_1=18/5$, $x_2=-4/5$.**

## When the rows already form a staircase

**LA 2.1 · 00:22:14–00:26:58 · Practice 04, Q6**

This is **triangular form**. The bottom equation has one unknown. Start there and feed each answer into the row above. That is back substitution.

```text
x₁ − 2x₂ +  x₃ = −1
      x₂ − 3x₃ =  5
            x₃ =  3
```

| Start here | Substitute what you know | Answer |
|---|---|---|
| Bottom | Already alone | $x_3=3$ |
| Middle | $x_2-9=5$ | $x_2=14$ |
| Top | $x_1-28+3=-1$ | $x_1=24$ |

## What if there is still a choice?

**LA 2.1 · 00:10:35–00:21:39, 00:28:43 · Practice 04, Q5**

For $x_1+2x_2=2$, choose any $x_2=t$. Then $x_1=2-2t$. The letter $t$ records the choice, so **$(2-2t,t)$ for any real $t$** describes the whole line. One point would answer only “give an example”.

In two variables, intersecting lines have one common point, separate parallel lines have none, and coincident lines have infinitely many. If the question names Gauss–Jordan, use page 26 instead of stopping at a staircase.

**Check only:** put the labelled values back into the original rows. For the staircase, $24-2(14)+3=-1$, $14-3(3)=5$, and $x_3=3$. For unequal coefficients, see the next page.

> [!question] Which equation starts back substitution?
> The bottom one, where the last unknown is already alone.
---

# 25 Solve a three-equation system

**Worksheet 3×3 elimination · LA 2.1, 00:21:39–00:28:38**

Where can you start if none of the equations has a letter on its own? Clear the first column below the top number. Then repeat in the next column. Keep every right-hand side visible.

```text
            x₁   x₂   x₃  │ right side
     A       3    1    2  │   3
     B       6   −1    1  │   3
     C       2    3    1  │   7
```

## Clear the first column

**B:** 3 times what gives 6? Two. Subtract two copies of A. **C:** 3 times what gives 2? Two thirds. Subtract two thirds of A. Do not change A itself.

| Working | First | Second | Third | Right |
|---|---|---|---|---|
| B minus twice A | $6-6$ | $-1-2$ | $1-4$ | $3-6$ |
| New B | 0 | −3 | −3 | −3 |
| C minus two thirds of A | $2-2$ | $3-2/3$ | $1-4/3$ | $7-2$ |
| New C | 0 | 7/3 | −1/3 | 5 |

## Clear the second column and work upwards

Divide the new B by −3. It says $x_2+x_3=1$. Subtract $7/3$ copies of this row from C. The last coefficient becomes $-1/3-7/3=-8/3$. The right side becomes $5-7/3=8/3$.

```text
        3x₁ + x₂ + 2x₃ = 3
              x₂ +  x₃ = 1
              (−8/3)x₃ = 8/3
```

| Start | Put the last answer back | Label the answer |
|---|---|---|
| Bottom | $(8/3)/(-8/3)$ | $x_3=-1$ |
| Middle | $x_2-1=1$ | $x_2=2$ |
| Top | $3x_1+2-2=3$ | $x_1=1$ |

**Check only:** A gives $3+2-2=3$, B gives $6-2-1=3$, C gives $2+6-1=7$. All three balance.

> [!question] Which operation made the second pivot positive?
> Dividing the entire row by −3. Each −3 became 1, including the right side.
---

# 26 Gauss–Jordan and free variables

**LA 2.2 · 00:04:18–00:09:24, 00:10:13–00:12:33**

The vertical bar replaces the equals signs. A **pivot** is the first non-zero number in a non-zero row of the staircase. Pivots move right as you go down, with zero rows at the bottom. In **reduced** form every pivot is 1 and the rest of its column is zero.

You may swap two rows, multiply a row by a non-zero number, or add a multiple of one row to another. Always include the entry after the bar.

## Solve x + y = 9 and x − y = 1

**Practice 05, Q8 · LA 2.2, 00:11:16–00:17:34**

1. **First column:** the top entry is already 1. How many copies of the top row will clear the 1 below? One. Subtract it from the second row.

```text
   x   y                 x   y
[  1   1 | 9 ]       [  1   1 |  9 ]
[  1  −1 | 1 ]   →   [  0  −2 | −8 ]
```

| Second row | x | y | Right side |
|---|---|---|---|
| Old minus top | $1-1$ | $-1-1$ | $1-9$ |
| New | 0 | −2 | −8 |

2. **Second column:** divide the whole second row by −2. Then subtract that new row from the top row to clear the 1 above it.

```text
  R₂ divided by −2       R₁ minus the new R₂
  [ 1   1 | 9 ]            [ 1   0 | 5 ]
  [ 0   1 | 4 ]       →    [ 0   1 | 4 ]
```

**Answer: $x=5$, $y=4$.** If a proposed pivot is zero, look below for a non-zero entry in that column and swap rows. If there is none, move right. Never divide by zero.

## Read the result before you stop

**LA 2.2 · 00:17:42–00:21:11 · Practice 05, Q6–7**

| What remains? | What to write |
|---|---|
| A contradiction such as `0  0 │ 1` | No solution: it says $0=1$. Look for this first. |
| Consistent, with a pivot for every unknown | One solution. Read the last column. |
| Consistent, with a variable column without a pivot | Infinitely many. Give each free variable its own letter. |

For `1 0 2 │ 3` and `0 1 −1 │ 4` followed by a zero row, $x_3$ is free. Set $x_3=t$. Then **$x_1=3-2t$, $x_2=4+t$, $x_3=t$**. The zero row just says $0=0$.

> [!question] Does a zero row mean no solution?
> No. Zero equals zero is harmless. Zero equals one is impossible.
---

# 27 Find an inverse

**LA 3.1 · 00:17:39–00:25:45**

An inverse undoes a transformation. If $Ax=b$, then $A^{-1}b$ takes you back to x. A rotation can be undone. If two different inputs land on the same output, you have lost the information needed to get back.

## “Explain how you would compute P inverse”

**LA 3.1 · 00:27:32–00:34:54**

> [!example] What to write
> Put the identity matrix of the same size beside P. Apply Gauss–Jordan to the **whole row**, including the right half. When the left half becomes the identity, the right half is $P^{-1}$. If the square left half cannot reduce to the identity, P has no inverse.

Why the identity? Each column of the inverse must solve $Px=e_i$ for one standard unit vector. Putting those vectors side by side solves all the systems at once.

## “Compute the inverse”

**Practice 07, Q7 · LA 3.1, 00:35:04–00:36:26; row moves from LA 2.2, 00:10:48**

```text
      (A │ I)                 Divide row 1 by 2
  [ 2  1 │ 1  0 ]             [ 1  1/2 │ 1/2  0 ]
  [ 5  3 │ 0  1 ]             [ 5   3  │  0   1 ]
```

To clear the 5, subtract five copies of the **new top row** from the bottom row.

| Bottom row | Left 1 | Left 2 | Right 1 | Right 2 |
|---|---|---|---|---|
| Working | $5-5$ | $3-5/2$ | $0-5/2$ | $1-0$ |
| Result | 0 | 1/2 | −5/2 | 1 |

```text
   Double row 2             Subtract half of row 2 from row 1
 [ 1  1/2 │ 1/2  0 ]          [ 1  0 │  3  −1 ]
 [ 0   1  │ −5   2 ]          [ 0  1 │ −5   2 ]
                                I       A⁻¹
```

**Practice 07, Q8 · LA 3.1, 00:23:53.** With $b=(1,2)$, the first row gives $3(1)-1(2)=1$ and the second gives $-5(1)+2(2)=-1$. So $x_1=1$, $x_2=-1$.

**For a 2 × 2 existence question** (LA 3.1, 00:26:05–00:27:28), label the rows $(a,b),(c,d)$. If $ad-cb=0$ there is no inverse. Practice 07, Q7: rows $(2,4),(1,2)$ give $2(2)-1(4)=0$. For a **non-zero** result, if the shortcut is allowed, swap a with d, negate b and c, then divide every entry by $ad-cb$.

> [!question] Where is the inverse when I finish?
> On the right, once the left is the identity.
---

# 28 Eigenvalue or eigenvector

**LA 2.3 · 00:04:25–00:08:41**

A matrix takes an arrow and produces another arrow. If the output is just the original arrow multiplied by one number, the input is an **eigenvector** and that number is its **eigenvalue**. The input cannot be the zero vector. A negative multiplier reverses direction.

## Given v, find the number

**Practice paper, eigenvectors Task 2 · LA 2.3, 00:04:25; LA 1.3, 00:12:18**

```text
                         v
                      [ −2 ]
                      [ −1 ]
                      [  2 ]
                    ─────────
     [  0  −20  −12 ] [ −4 ]     0 + 20 − 24
 A = [ −2   −6   −6 ] [ −2 ]     4 +  6 − 12
     [  4    4    8 ] [  4 ]    −8 −  4 + 16
```

**−2 times what gives −4?** Two. The other entries agree: $(-1)2=-2$ and $2(2)=4$. So $Av=2v$ and **$\lambda=2$**. A zero input entry must give zero there. Use a non-zero entry to find the multiplier.

## Given the number, find all the vectors

**LA 2.3 · 00:09:32–00:17:12; LA 2.2 · 00:11:16 · Same task**

Start from $Av=2v$. Move the right side over: $(A-2I)v=0$. Subtract 2 **only on the diagonal**. The right side is zero in every row.

```text
 [ −2  −20  −12 │ 0 ]        [ 1   10    6 │ 0 ]   Divide row 1 by −2.
 [ −2   −8   −6 │ 0 ]   →    [ 0   12    6 │ 0 ]   Add twice new row 1.
 [  4    4    6 │ 0 ]        [ 0  −36  −18 │ 0 ]   Subtract 4 × new row 1.

 [ 1   10    6 │ 0 ]         [ 1   0    1 │ 0 ]   Subtract 10 × row 2.
 [ 0    1  1/2 │ 0 ]    →    [ 0   1  1/2 │ 0 ]   Keep row 2.
 [ 0  −36  −18 │ 0 ]         [ 0   0    0 │ 0 ]   Add 36 × row 2.
   ↑ Divide row 2 by 12 before the last two moves.
```

There is no pivot for $x_3$. Set $x_3=t$. Row 1 says $x_1=-t$; row 2 says $x_2=-t/2$. **All:** $(-t,-t/2,t)$ with $t\ne0$. **One:** choose $t=2$ to get $(-2,-1,2)$.

**LA 2.3 · 00:18:06.** For a triangular or diagonal matrix, read the eigenvalues off the diagonal. The practice matrix above is neither. The question supplies its eigenvalues. LA 2.3, 00:17:12, does not give a general hand algorithm for finding them from an arbitrary matrix.

> [!question] Can t be zero in the eigenvector set here?
> No. That choice produces the zero vector.
---

# 29 Row reduction for 4 and −4

**Practice paper, eigenvectors Task 2(a) · LA 2.3, 00:09:32; LA 2.2, 00:10:48–00:17:34**

Use the same A as page 28. Each time **start from A again**, not from the reduced rows for the last eigenvalue. The right side stays zero. These are whole-row instructions; each one uses the latest rows.

## When λ is 4, a row vanishes early

```text
     A − 4I                    After clearing column 1
 [ −4  −20  −12 │ 0 ]          [ 1    5    3 │ 0 ]
 [ −2  −10   −6 │ 0 ]    →     [ 0    0    0 │ 0 ]
 [  4    4    4 │ 0 ]          [ 0  −16   −8 │ 0 ]
```

1. Divide row 1 by −4. Add twice that new row to row 2. Subtract four times the new row from row 3.
2. Swap rows 2 and 3. Divide the non-zero row by −16. The pivot is $(-16)/(-16)=1$. Its neighbour is $(-8)/(-16)=1/2$.
3. Subtract five copies of row 2 from row 1. The last entry before the bar is $3-5(1/2)=1/2$.

The two equations say $x_1+x_3/2=0$ and $x_2+x_3/2=0$. Set $x_3=t$. **All vectors:** $(-t/2,-t/2,t)$ for $t\ne0$. For one, take $t=2$: **(−1, −1, 2)**.

## When λ is −4, subtract a negative

**First entry:** $0-(-4)=4$. The next two diagonal entries are $-6-(-4)=-2$ and $8-(-4)=12$. Off the diagonal, copy A.

```text
     A − (−4)I                 After clearing column 1
 [  4  −20  −12 │ 0 ]          [ 1   −5   −3 │ 0 ]
 [ −2   −2   −6 │ 0 ]    →     [ 0  −12  −12 │ 0 ]
 [  4    4   12 │ 0 ]          [ 0   24   24 │ 0 ]
```

1. Divide row 1 by 4. Add twice that row to row 2 and subtract four copies from row 3.
2. Divide row 2 by −12. It becomes (0, 1, 1 │ 0). Subtract 24 copies from row 3. Add five copies to row 1.
3. The equations are $x_1+2x_3=0$ and $x_2+x_3=0$. **All vectors:** $(-2t,-t,t)$ for $t\ne0$. For $t=1$, take **(−2, −1, 1)**.

> [!question] What is −16 divided by −16?
> 1. A non-zero pivot divided by itself must become 1.
---

# 30 Build P and D

**LA 3.2 · 00:07:32–00:09:26 · Practice paper, eigenvectors Task 2(b)**

An eigendecomposition writes $A=PDP^{-1}$. Every column of P needs a partner in the **same position** on the diagonal of D. P must be invertible.

**LA 2.3, 00:09:32** · Repeat the reduction on page 28 for each supplied value. Here are the two non-zero reduced equations in each case. Choose a non-zero last entry to give whole numbers.

| Eigenvalue | First row | Second row | A column for P |
|---|---|---|---|
| 2 | $x_1=-x_3$ | $x_2=-x_3/2$ | $(-2,-1,2)$ |
| 4 | $x_1=-x_3/2$ | $x_2=-x_3/2$ | $(-1,-1,2)$ |
| −4 | $x_1=-2x_3$ | $x_2=-x_3$ | $(-2,-1,1)$ |

```text
        P                  D                 P⁻¹
 [ −2  −1  −2 ]       [ 2  0   0 ]       [ −1   3   1 ]
 [ −1  −1  −1 ]       [ 0  4   0 ]       [  1  −2   0 ]
 [  2   2   1 ]       [ 0  0  −4 ]       [  0  −2  −1 ]
```

## What does each matrix do?

**LA 3.2 · 00:12:59–00:18:00**. Read a product acting on an input **from right to left**. The inverse expresses the input in the eigenvector directions. D stretches or reverses those components. P puts the pieces back into the original coordinates.

| If the question asks for… | Stop when… |
|---|---|
| Just D | You have the eigenvalues on the diagonal in the supplied order and zeros elsewhere. |
| A construction of P and D | You have named which eigenvector goes with each value and shown the two matrices. |
| An explanation of how to find the inverse | You have described the whole-row procedure on page 27. |
| The actual inverse, with working | Use the six-column layout on page 31. |
| A power or the original A | Use page 32. |

**Check the pairing, not the appearance.** The first column is $(-2,-1,2)$. Page 28 gives its output $(-4,-2,4)$. The multiplier is **2**, so the first diagonal entry must be 2. Changing the order of columns means changing the order of their partners too.

**Sample 2(b) · Revision 00:27:06–00:32:28.** When the supplied eigenvalues in column order are −3, 3, 1, D alone is:

```text
 [ −3   0   0 ]
 [  0   3   0 ]
 [  0   0   1 ]
```

> [!question] If I swap columns of P, what else moves?
> The matching diagonal entries of D.
---

# 31 Compute P inverse by hand

**Practice paper, Task 2(b) · LA 3.1, 00:27:32–00:36:26; LA 2.2, 00:11:16**

You want the identity on the left. **Whatever you do before the bar, do after it too.** Draw one long row, not two independent matrices.

```text
           P     │     I
     [ −2  −1  −2 │ 1  0  0 ]
     [ −1  −1  −1 │ 0  1  0 ]
     [  2   2   1 │ 0  0  1 ]
```

## Pivot 1 · What turns −2 into 1?

Divide row 1 by −2. Add that row to row 2. Subtract twice that row from row 3.

```text
     [ 1   1/2   1 │ −1/2    0   0 ]
     [ 0  −1/2   0 │ −1/2    1   0 ]
     [ 0    1   −1 │    1    0   1 ]
```

## Pivot 2 · What turns −1/2 into 1?

Multiply row 2 by −2. It becomes (0, 1, 0 │ 1, −2, 0). Subtract one copy from row 3 and half a copy from row 1.

```text
     [ 1    0    1 │ −1    1   0 ]
     [ 0    1    0 │  1   −2   0 ]
     [ 0    0   −1 │  0    2   1 ]
```

## Pivot 3 · Do the minus signs on the right change too?

Yes. Multiply row 3 by −1, including the 2 and the 1. Now subtract the new row 3 from row 1. Keep the bar in the working:

```text
Old row 1          1   0   1 │ −1    1    0
Subtract row 3     0   0   1 │  0   −2   −1
                   ──────────┼─────────────
New row 1          1   0   0 │ −1    3    1
```

The middle entry on the right is $1-(-2)=3$. The last is $0-(-1)=1$. Row 2 already has a zero in column 3. Leave it alone.

```text
           I      │      P⁻¹
     [ 1   0   0  │ −1    3    1 ]
     [ 0   1   0  │  1   −2    0 ]
     [ 0   0   1  │  0   −2   −1 ]
```

> [!question] Why is the new right-hand middle entry 3?
> The subtraction is 1 minus negative 2, not 1 minus 2.
---

# 32 Matrix powers and rebuilding A

**Practice paper, Task 2(c) · LA 3.2, 00:18:00–00:21:12; LA 3.1, 00:15:35**

For $A^5+3A^3$, why can we work on just three numbers? In $(PDP^{-1})(PDP^{-1})$, the neighbouring $P^{-1}P$ becomes I. Repeating this leaves P at the start and its inverse at the end.

$$A^5+3A^3=P(D^5+3D^3)P^{-1}$$

## First work on the diagonal

| d | Fifth power | Three times the cube | Add |
|---|---|---|---|
| 2 | 32 | $3(8)=24$ | 56 |
| 4 | 1024 | $3(64)=192$ | 1216 |
| −4 | −1024 | $3(-64)=-192$ | **−1216** |

Both powers of −4 are **odd**, so both terms are negative. The coefficient 3 multiplies the cube. It is not cubed itself.

## Now use the paper layout twice

**LA 3.1 · 00:12:12–00:15:31.** Put the diagonal above the gap. Column 1 of P gets multiplied by 56, column 2 by 1216, column 3 by −1216.

```text
                         [ 56      0       0 ]
                         [  0   1216       0 ]
                         [  0      0   −1216 ]
                         ─────────────────────
        [ −2  −1  −2 ]   [ −112  −1216   2432 ]
    P   [ −1  −1  −1 ]   [  −56  −1216   1216 ]
        [  2   2   1 ]   [  112   2432  −1216 ]
```

Move that answer to the left. Put the inverse from page 31 above the gap.

```text
                           [    −1      3      1 ]
                           [     1     −2      0 ]
                           [     0     −2     −1 ]
                           ───────────────────────
   [ −112  −1216   2432 ]  [ −1104  −2768  −2544 ]
   [  −56  −1216   1216 ]  [ −1160   −168  −1272 ]
   [  112   2432  −1216 ]  [  2320  −2096   1328 ]
```

**Top right:** $(-112)(1)+(-1216)(0)+2432(-1)=-2544$. The last column of the inverse ends in **−1**.

**If asked to recover A instead:** use the original diagonal 2, 4, −4 in the first layout, then multiply by the same inverse. No powers. LA 3.2, 00:07:32.

> [!question] Why is the last diagonal result negative?
> Both powers are odd. Both terms are negative.
---

# 33 Singular values and SVD

**LA 3.3 · 00:01:47–00:03:46**

A rectangular matrix can take an input with two entries and return three. It cannot simply scale that original two-entry vector. Instead we use a **pair**: the right vector $v$ goes in, and a scaled copy of the left vector $u$ comes out.

> [!important] If the question asks for two relationships, write both
> $$Av=\sigma u,\qquad A^Tu=\sigma v.$$
> For $A$ of size $m\times n$, $u$ has **m** entries and $v$ has **n**. Both equations use the same singular value $\sigma$.

## Find σ without rounding

**Practice paper, SVD Task 3(a) · LA 3.3, 00:02:19–00:03:14**

```text
     A            v₁        v₂          u₁             u₂
 [ 0  −1 ]       [ 1 ]     [ 0 ]       [ 0 ]       [ −1/√10 ]
 [ 1   0 ]       [ 0 ]     [ 1 ]       [ 1 ]       [    0   ]
 [ 0   3 ]                             [ 0 ]       [  3/√10 ]
```

- $Av_1$ picks out column 1, $(0,1,0)$. It already equals $u_1$, so $\sigma_1=1$.
- $Av_2$ picks out column 2, $(-1,0,3)$. What turns $3/\sqrt{10}$ into 3? Multiply by $\sqrt{10}$. That also turns $-1/\sqrt{10}$ into −1. So $\sigma_2=\sqrt{10}$.

## Describe the three matrices in general

**LA 3.3 · 00:08:47–00:14:12; Revision · 00:34:44, 00:36:26, 00:43:14**

```text
    A       =        U             Σ             Vᵀ
  m × n           m × m          m × n          n × n
                [ ↓  ↓  … ]    [ σ₁  0  … ]    [ ← v₁ᵀ → ]
                [ u₁ u₂ … ]    [  0 σ₂  … ]    [ ← v₂ᵀ → ]
                [ ↓  ↓  … ]    [  0  0  … ]    [    …    ]
```

In the full SVD, U and V are orthogonal. Their columns are perpendicular unit vectors. $\Sigma$ has as many diagonal positions as the smaller of m and n. Its singular values are non-negative. Extra rows or columns are zero. Keep each column, value and row together if you reorder them.

**Task 3(b)** asks for the compact product. For this example the two pairs above give a $3\times2$ U, a $2\times2$ diagonal with 1 and $\sqrt{10}$, and $V^T=I_2$ in the given pair order. The recording discusses extra columns at 00:13:43 but does not give a separate worked compact algorithm.

**If given the Gram matrix** (LA 3.3, 00:05:22): the singular values are square roots of the eigenvalues of $A^TA$. Do not square them again.

> [!question] How big is the middle matrix in a full SVD?
> The same size as the original matrix.
---

# 34 Singular vectors and compact SVD

## Given σ, recover the missing singular vector

**LA 3.3, 00:02:11–00:03:46 and 00:20:30–00:21:41 · Practice SVD Task 3, second pair**

```text
                      v₂
                    [ 0 ]
                    [ 1 ]
                    ─────
       [ 0  −1 ]    [ −1 ]             [ −1/√10 ]
   A = [ 1   0 ]    [  0 ]  ÷ √10  =   [    0   ]  = u₂
       [ 0   3 ]    [  3 ]             [  3/√10 ]
```

Here $Av_2=\sigma_2u_2$. Divide the output by $\sqrt{10}$, not by 10. In the other direction the recorded equation is $A^Tu=\sigma v$. For non-zero σ, $v=(A^Tu)/\sigma$. The recording works the first direction. The second line reads the other defining equation backwards. Do not divide by zero.

**Starting with the Gram matrix** (LA 3.3, 00:05:22 and 00:19:36). In this question $A^TA$ is diagonal with entries 1 and 10. Its unit eigenvectors give the right vectors, here $(1,0)$ and $(0,1)$. Square roots give the paired singular values, 1 and $\sqrt{10}$. There are two diagonal positions for this 3 × 2 matrix. 

## Build the compact product from the two pairs

**Practice paper, SVD Task 3(b) · LA 3.3, 00:09:01–00:14:12; Revision 00:43:14.** Building U is **copying**, not multiplying. Write the first u down column 1 and the second down column 2. Write the matching v vectors across the rows of the last matrix.

```text
         U                 Σ             Vᵀ
  [ 0  −1/√10 ]        [ 1    0 ]      [ 1  0 ]
  [ 1     0   ]        [ 0  √10 ]      [ 0  1 ]
  [ 0   3/√10 ]

       3 × 2             2 × 2           2 × 2
```

The question numbers the pair with value 1 first. Keep that pairing here. **Check only:** multiplying the second column of U by $\sqrt{10}$ gives $(−1,0,3)$, the original second column of A.

This uses the paired columns in the question. For **full** U there is one more column. The recording does not work through how to complete that basis or every zero-value case. Do not invent a third singular value.

> [!question] Do I multiply the u vectors to make U?
> No. Copy them side by side as columns.
---

# 35 Rebuild M and measure the error

**LA 3.3 · 00:14:56–00:19:36; Revision · 00:48:21–00:53:39 · Sample 2(c)**

Think of the SVD as a sum of small pictures, one per singular value. Each picture is a **column times a row**, scaled by its $\sigma$. To recover M, add the pictures. A column of U with no matching singular value contributes nothing.

$$M=\sigma_1u_1v_1^T+\sigma_2u_2v_2^T$$

## Take out the common factors first

For the first pair the factor is $1/(\sqrt2\sqrt2)=1/2$. For the second it is $\sqrt3/(\sqrt6\sqrt2)=1/2$. Keep both factors outside until the end. Now every entry in the working is a whole number.

```text
  First pair                     Second pair
                [ −1   1 ]                       [ 1   1 ]
                ──────────                       ─────────
        [  0 ]  [  0   0 ]               [ −2 ]  [ −2  −2 ]
        [  1 ]  [ −1   1 ]               [  1 ]  [  1   1 ]
        [ −1 ]  [  1  −1 ]               [  1 ]  [  1   1 ]
```

In the first block, the bottom left is $(-1)(-1)=1$. Add the two blocks entry by entry, then put back the common half.

```text
            [ −2  −2 ]       [ −1  −1 ]
  M = 1/2 × [  0   2 ]   =   [  0   1 ]
            [  2   0 ]       [  1   0 ]
```

## “Set the second singular value to zero”

**LA 3.3 · 00:21:42–00:25:07; Revision · 01:06:26**

Only the first term remains in $M_1$. The difference $M-M_1$ is exactly the second term you removed, **including its half**.

```text
       M₁                 M − M₁
 [   0     0  ]        [ −1    −1  ]
 [ −1/2   1/2 ]        [  1/2   1/2 ]
 [  1/2  −1/2 ]        [  1/2   1/2 ]
```

**Largest absolute difference: 1.** That is the biggest change to any single entry. It tells you the worst error in the approximation, not how many entries changed.

**Why keep fewer terms?** LA 3.2, 00:21:12; LA 3.3, 00:21:42 and 00:25:14. In image compression fewer terms save storage but lose detail. In principal component analysis (PCA), look for directions along which the data vary most. A picture can lose an axis and still show the main differences between points.

> [!question] What is the largest absolute entry of the difference?
> 1, because the dropped block still has its factor of one half.
---

# 36 Spectral form, compression and PCA

**LA 3.2 · 00:04:50–00:07:32, 00:09:36–00:12:59**

## Can I use the transpose instead of the inverse?

First look at **A**, not at how neatly someone wrote P. For a real symmetric matrix, each entry agrees with its mirror across the diagonal. In the practice question:

```text
            column 2
               ↓
        [  0  −20  −12 ]
row 2 → [ −2   −6   −6 ]
        [  4    4    8 ]
```

Compare −20 with −2. One mismatch is enough: this A is not symmetric. It has the eigendecomposition on page 30, but not a real orthogonal spectral decomposition.

For real symmetric A, you can choose perpendicular eigenvectors of length 1. Such a P is **orthogonal**. Then $P^TP=I$, so $P^{-1}=P^T$ and $A=PDP^T$. A non-unit column only tells you that **this particular P** is not orthogonal.

## How much of the vector points in each direction?

**LA 3.2 · 00:04:50–00:06:49.** When the directions are perpendicular unit vectors and the input can be written using them, dot the input with each direction to find its multiplier.

Using the axes from LA 1.1, 00:05:12, and the vector $(6,4)$ from LA 1.2, 00:03:44:

| Direction | Dot product | Contribution |
|---|---|---|
| $(1,0)$ | $6(1)+4(0)=6$ | $(6,0)$ |
| $(0,1)$ | $6(0)+4(1)=4$ | $(0,4)$ |

Adding the two contributions gives $(6,4)$. For a spectral decomposition the columns of P play the role of these directions.

## Which term should I keep?

**LA 3.3 · 00:21:42–00:24:11, 00:26:18–00:27:26.** For image compression, keep the larger singular values and their vectors. In the lecture’s PCA picture the **rows of $V^T$** give the directions. The first shown direction follows the greatest spread; the second is perpendicular to it.

**Different instruction:** if the paper tells you to set the **second** value to zero, do exactly that. Page 35 removes the second term, even though it is larger. The question chose the term for you.

> [!question] What is the quickest symmetry check in this example?
> Compare −20 with −2 across the diagonal. They differ.
---

# 37 Data types and measurement levels

**Stats 1.1 · 00:00:29–00:09:00**

Start with **one row** of the data. Who or what does it describe? That is one observation. Now point to **one column**. What did you record for each person or object? That is a variable. The number of variables tells you how many dimensions you have.

Descriptive statistics summarise what you observed. Inference uses a sample to say something about the larger population.

## The question asks for both type and level

**Stats 1.1 · 00:07:39, 00:12:02–00:19:30**

First decide what the values mean. Can you do arithmetic with them, or are they labels?

| Type | What you recorded | Example |
|---|---|---|
| Categorical | A label or group, even if written as a number | Job title, degree, star rating |
| Discrete numerical | A count with separate possible values | Number of dental visits |
| Continuous numerical | A measurement that could lie between two readings | Weight of a book |

Now say what comparisons you can defend. Stop at the first “no”.

| Ask in this order | If no | If yes |
|---|---|---|
| Can I put the categories in a meaningful order? | **Nominal** | Ask about gaps |
| Does the same step mean the same increase throughout? | **Ordinal** | Ask about zero |
| Does zero mean none of the quantity, so twice as much makes sense? | **Interval** | **Ratio** |

**Sample 3(b) · Revision 01:44:49–01:45:34**

> [!example] “Explain your reasoning”
> Film stars are **categorical and ordinal**. Three stars ranks above two, but the improvement from one to two need not be the same as from two to three. That rules out an interval scale.

**Stats 1.1, 00:19:35–00:21:05.** The lecturer says Likert responses look ordinal but are often treated as interval. That treatment assumes equal gaps. For a price *band*, the label names a range, not the exact price paid.

## When were the observations made?

**Stats 1.1 · 00:09:00; Revision · 01:43:44 · Sample 3(a)**

- Different companies in **2017**: cross-sectional. The time stays fixed and the company changes.
- **Annual CEO compensation at one company**, 2010–2017: time series. You track the same measure each year. The jobholder need not stay the same.

**Stats 1.1, 00:15:49.** Fahrenheit temperatures have meaningful differences but no true zero. A book’s weight does have a true zero. For ordered bands use 40. For exact observations use 41.

> [!question] Are three stars three times as good as one?
> No. A ranking alone does not justify ratios.
---

# 38 Graphs and frequency tables

**Stats 1.2 · 00:01:37–00:06:45**

The lecture has 44 price-to-earnings ratios. Does the reader need to recover the original numbers, see clusters, or see a trend? That decides the graph.

| What do you need to see? | What to draw |
|---|---|
| Individual values in order | **Stem and leaf**. For 7 and 9 write `0 : 7 9`. Key: `1 : 3` means 13. Repeat leaves for repeats. |
| Ties in a short list | **Dot plot**. Four occurrences of 10 make four dots stacked over 10. |
| Shape of a numerical distribution | **Histogram**. Use adjoining intervals, with no double counting at a boundary. |

## Build the histogram from counts

**Stats 1.2 · 00:06:45–00:15:00 · The 44 ratios**

If no intervals are supplied, choose them first (page 40). Put 10 in the **second** group, not both. The groups have equal width. Divide a count by 44 for its relative frequency. Keep a running total for “how many below…?”

| Interval | Count | Share | Running count |
|---|---|---|---|
| $0\le x<10$ | 2 | 4.55% | 2 |
| $10\le x<20$ | 24 | 54.55% | 26 |
| $20\le x<30$ | 11 | 25.00% | 37 |
| $30\le x<40$ | 4 | 9.09% | 41 |
| $40\le x<50$ | 1 | 2.27% | 42 |
| $50\le x<60$ | 2 | 4.55% | 44 |

![[afods43-frequency.svg|520]]

There are **37 below 30**, but only **11 from 20 up to 30**. The plot peaks in the 10s and has a long right tail. Call this **right-skewed** (00:14:51–00:18:10). Look for separate peaks and isolated values too.

**Practice 20, Q10.** If the first interval instead includes 10, the four 10s move into the first group. Its count rises from 2 to 6. The next count falls from 24 to 20. The total stays 44.

> [!question] How many ratios are below 30?
> 37. The count 11 covers only the interval from 20 up to 30.
---

# 39 Stem and leaf, graphs and scales

**Stats 1.2 · 00:01:37–00:06:45 · Practice 20, Q1**

The values are 23, 31, 25, 47, 31, 28, 25 and 9. A stem-and-leaf plot keeps the original numbers. Start with the tens on the left, then write each final digit in order. A repeated number gets a repeated leaf.

```text
Tens │ Units
  0  │ 9
  1  │
  2  │ 3 5 5 8
  3  │ 1 1
  4  │ 7

Key: 2 │ 5 means 25
```

**Check only:** eight leaves for eight observations. The empty 1 row shows there were no values from 10 to 19.

## Which graph tells the story?

**Stats 1.2 · 00:18:11–00:26:50**

| What you want to compare | What to put on the page |
|---|---|
| Frequencies across intervals | A frequency polygon. Join midpoint frequencies and add zero at each end. |
| Running totals | An ogive. Plot the cumulative total at each upper boundary. |
| Change over time | A line graph. On a log scale, equal factors such as successive doublings give equal steps. |
| Distinct categories | Separate bars. A pie shows shares of one whole. |
| A pair of measurements per case | A scatterplot. Keep the two measurements together. |

## How much does a cropped axis exaggerate the change?

**Stats 1.2 · 00:27:03 · Practice 20, Q12.** Two bars read 2.4 and 3.0. The vertical axis starts at 2.1.

| Compare | First bar | Second bar | Second divided by first |
|---|---|---|---|
| Visible height | $2.4-2.1=0.3$ | $3-2.1=0.9$ | 3 |
| Actual value | 2.4 | 3.0 | 1.25 |

**Answer in words:** the second bar looks three times as tall, but the actual value is only 25% higher. The cut-off baseline exaggerates the difference.

> [!question] What do you read before comparing the heights?
> The starting value of the vertical axis and the distance between ticks.
---

# 40 Price bands, counts and bin widths

**Stats 1.1, 00:14:13–00:18:57; Stats 1.3, 00:05:31–00:07:15 and 00:36:36–00:37:24**

## What do the numbers in the table mean?

| What is recorded? | What can you calculate? |
|---|---|
| Exact values with counts | Multiply each value by its count. Divide the sum by the number of observations. |
| Ordered bands, with no individual prices | Find the most frequent band. Count along the ordered bands to locate the middle observation or observations. The exact mean price is unknown. |
| Codes that stand for categories | A code identifies a label. Arithmetic on the codes does not give an average price. |

**Stats 1.3, 00:36:36.** Three 10s and four 8s give $(3\times10+4\times8)/7=62/7\approx8.86$. You know the actual value of each observation here.

**Do you know the exact prices?** The recording works with repeated values, not interval midpoints. I did not find a worked midpoint-estimation procedure in the recordings. Do not report an exact mean from bands. If the two middle ranks fall in different categories, identify both positions rather than averaging their labels.

**Practice 21, Q2.** In 10, 10, 11, 12, 13, 13, the highest frequency is two. Both 10 and 13 are modes. When every value is unique there is no single most frequent value.

## Choose the intervals before counting

**Stats 1.2, 00:08:28–00:12:13 · Practice 20, Q4 and Q6**

The smallest value is 3, the largest is 47. You want five bins.

| Step | Working |
|---|---|
| Find the range and rough width. | $47-3=44$, then $44/5=8.8$. |
| Pick a convenient width that covers the data. | Width 10, starting at 0 and ending at 50. |
| Use each boundary once. | 0 to under 10, 10 to under 20, and so on. A 30 belongs in the fourth bin. |
| Count all the observations. | Q6 gives 3, 9, 5, 2. They sum to 19, not the stated 20. One observation is unaccounted for. |

**What can I conclude?** Stats 1.3, 00:05:31–00:06:43. With ordered bands, write running counts alongside the bands. Mark the middle rank or pair of ranks. If both marks sit inside one band, you can name the median band, not an exact median price. The January worksheet mentions this question but gives no prices.

> [!question] Do the bands tell me the exact prices?
> No. Counts can locate a band without recovering individual prices.
---

# 41 Means, median, mode and growth

**Stats 1.3 · 00:02:45–00:08:00 · F1, Central Tendency**

The **mean** is the balance point. The **median** is the middle position in sorted order. The **mode** is the most common value. Start by deciding which of those ideas makes sense for the data.

| Data | What you can say |
|---|---|
| Unordered names | Count them and give the mode. There is no middle name in a meaningful order. |
| Ordered categories | Mode and median category make sense. Averaging category codes assumes gaps you may not have. |
| Measured amounts | Mean and median both make sense. A few very large values can pull the mean towards them. |

## Find all three

**Practice 21, Q1 · Stats 1.3, 00:02:45 and 00:05:06**

```text
Position   1   2   3   4   5   6   7   8
Value      2   4   4   4   5   5   7   9
                       ↑   ↑
                    middle pair
```

| Asked for | Working | Answer |
|---|---|---|
| Mean | Sum 40, divide by all 8 observations | 5 |
| Median | Positions 4 and 5 hold 4 and 5. Average them. | 4.5 |
| Mode | Three 4s, more than any other value | 4 |

With a frequency table, count **observations**, not rows. For the list above, the first four values end at 4. The fifth starts the 5s. For an odd count there is just one middle observation.

## Which other average fits the wording?

**Stats 1.3 · 00:08:00–00:12:05, 00:35:08–00:37:14 · F1**

- **Growth over several periods** (Practice 21, Q4). Revenue goes $100\to150\to150$. The growth factors are 1.5 and 1. The same factor applied twice must give 1.5 overall. The geometric mean factor is $\sqrt{1.5\times1}$. Subtract 1: about **22.47% per year**, not 25%.
- **Different contributions** (Practice 21, Q12). The weights $0.5+0.3+0.2=1$. The weighted mark is $0.5(60)+0.3(70)+0.2(90)=69$.
- **Exact repeated values:** use value times frequency, then divide by the total count. The worked table decision is on page 40.
- **Midrange** uses the extremes: $(\min+\max)/2$. A **trimmed mean** removes the specified share from each end before averaging. The recording rounds the number removed down to a whole observation (00:10:54).

> [!question] Are the two middle values always observations 4 and 5?
> Only for a sorted list of eight. Count observations, not table rows.
---

# 42 Spread, variance and z-scores

**Stats 1.3 · 00:12:05–00:18:30 · F1, Dispersion**

How far apart are the extremes? The **range** is maximum minus minimum. How far do the values sit from the mean? That second question needs all the observations.

## Sample variance and standard deviation

**Practice 21, Q5 · Stats 1.3, 00:13:55**

For 5, 7, 9 the mean is $(5+7+9)/3=7$. The range is $9-5=4$. To measure spread about 7, fill one column at a time.

| Value | Difference from 7 | Square of that difference |
|---|---|---|
| 5 | $5-7=-2$ | 4 |
| 7 | $7-7=0$ | 0 |
| 9 | $9-7=2$ | 4 |
| Total | 0 | 8 |

The signed differences cancel. Squaring keeps both contributions. This is a **sample**, so divide the last total by $n-1=2$. The variance is $s^2=8/2=4$. Take the square root to get **$s=2$**, in the original units. For a whole population use the population row on F1 and divide by N.

## Which group varies more relative to its size?

**Stats 1.3 · 00:16:35 · Practice 21, Q6**

The coefficient of variation expresses the standard deviation as a percentage of the mean. Group A: $100(10/50)=20\%$. Group B: $100(30/200)=15\%$. B has the larger standard deviation but **A has more relative spread**.

## How unusual is one score?

**Stats 1.3 · 00:18:30–00:24:50 · Practice 21, Q7–8**

A score of 85 in a group with mean 70 and standard deviation 5 is $(85-70)/5=3$ standard deviations above the mean. This signed distance is the **z-score**. Exactly 3 is not *more than* 3.

| What do we know about the shape? | What can we say about 60 to 80, two standard deviations either side? |
|---|---|
| No shape specified | Chebyshev: at least $1-1/2^2=75\%$. At least 60 out of 80. |
| Roughly normal | About 95%, so about 76 out of 80. |

For a normal shape, the approximate shares within one, two and three standard deviations are 68%, 95% and 99.7%. For arbitrary shapes Chebyshev gives a lower bound $1-1/k^2$ for $k>1$. Do not present a lower bound as the exact share.

**Stats 1.3, 00:21:25.** After standardising the whole list, its mean is 0 and its standard deviation is 1. A z-score of 3 refers to one person, not a new average.

> [!question] Why take the square root after finding variance?
> It returns the spread to the original units.
---

# 43 Quartiles, box plots and skew

**Stats 1.3 · 00:24:52–00:28:20 · F1, IQR and Midhinge**

Quartiles divide the sorted list into four parts. The middle half lies between $Q_1$ and $Q_3$.

## Work from the raw list

**Practice 21, Q9 · Stats 1.3, 00:27:27 and 00:28:16–00:31:44**

```text
 Lower half          Upper half
 1   3   5   7   │   9   11   13   15
       ↑         ↑          ↑
      Q₁       median       Q₃
```

| Find | Calculation | Answer |
|---|---|---|
| Median of lower half | $(3+5)/2$ | $Q_1=4$ |
| Median of whole list | $(7+9)/2$ | $Q_2=8$ |
| Median of upper half | $(11+13)/2$ | $Q_3=12$ |
| Interquartile range | $12-4$ | IQR = 8 |
| Inner fences | $4-1.5(8)$ and $12+1.5(8)$ | −8 and 24 |

A new value of 30 is past 24, so it is an outlier. The outer upper fence is $12+3(8)=36$, so 30 is not extreme. The **midhinge** is $(4+12)/2=8$.

## Sketch from a five-number summary

**Sample 3(c) · Revision 01:46:40–01:50:21**

The question asks for a simple sketch **without fences**. Label the axis. Draw the box from 61 to 85, put the median at 77, and extend the whiskers to 42 and 96.

![[afods-boxplot.svg|500]]

**Describe it:** the lower part of the box spans $77-61=16$, the upper just $85-77=8$. The longer lower whisker also suggests **left skew**.

**Another percentile?** Stats 1.3, 00:25:43; Practice 21, Q10. For 73 sorted values the lecture places the 95th percentile at $0.95(73)=69.35$. Go 35% of the way from observation 69 to 70. With 40 and 44 that gives $40+0.35(44-40)=41.4$.

**If asked to quantify skew** (Stats 1.3, 00:38:26), Pearson’s median-based measure is $3(\bar x-\text{median})/s$. A mean above the median gives a positive result. For the eight evenly spaced values above both centres are 8, so it is zero.

**Odd list?** Follow any convention the paper specifies. At 00:27:27 the recording is unclear on including the median in both halves.

> [!question] Which side names the skew?
> The longer tail. Here the scores stretch further to the left.
---

# 44 Probability: out of how many?

**Stats 2.1 · 00:00:30–00:07:14 · Practice 23, Q3**

A café recorded 60 payments. Of these, 12 were cash, 18 card and 30 phone. Pick one of those payments. How likely is it to be cash?

Start with two questions. **Which payments count as a match?** The 12 cash payments. **Which payments could have been picked?** All 60. Put the matching count on top and the eligible count underneath.

$$P(\text{cash})=\frac{12}{60}=0.20=20\%$$

The P means “the probability of”. The fraction, decimal and percentage all describe the same share.

| Result | Count | Divide by the total | Share |
|---|---|---|---|
| Cash | 12 | $12/60=0.20$ | 20% |
| Card | 18 | $18/60=0.30$ | 30% |
| Phone | 30 | $30/60=0.50$ | 50% |
| All payments | 60 | $60/60=1$ | 100% |

**Check only:** $0.20+0.30+0.50=1$. These three groups cover all payments and no payment appears twice. Otherwise you could not simply add them.

## Translate the lecturer’s words

**Stats 2.1, 00:00:30–00:05:06 · Practice 23, Q1–2.** Flip one coin. Before looking at the answer, write down what could happen.

| Word | Plain meaning | Coin example |
|---|---|---|
| Experiment | What you do | Flip the coin once |
| Outcome | One possible result | Heads |
| Sample space | All possible results | Heads, tails |
| Event | The results that match your question | “Get heads” matches one result |

An event with just one outcome is **simple**. One with several outcomes is **compound**. An impossible event has probability 0. Something certain has probability 1.

**What changes the bottom number?** If the question says **given**, **among** or **of those**, the whole sample may no longer be eligible. Turn to page 48 before dividing.

> [!question] Why is the chance of card payment not 18 divided by 30?
> All 60 payments could have been selected. The 30 counts only phone payments.
---

# 45 Count outcomes or use observations?

**Stats 2.1 · 00:07:29–00:16:53 · Practice 23, Q4, Q7–8 and Q12**

If two fair dice are rolled, is a total of 2 just as likely as a total of 11? The list of totals hides how many ways each one can happen. Count the **pairs** first.

## Equally likely results: classical probability

**Stats 2.1, 00:14:29–00:15:55.** Put the first roll down the left and the second across the top. Write their sum in each cell. The lecture asks for 7. The practice question asks for 2 and 11.

| First / second | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| 1 | **2** | 3 | 4 | 5 | 6 | 7 |
| 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| 5 | 6 | 7 | 8 | 9 | 10 | **11** |
| 6 | 7 | 8 | 9 | 10 | **11** | 12 |

There are $6(6)=36$ equally likely cells. Only (1,1) gives 2, so the probability is **1/36**. Both (5,6) and (6,5) give 11, so it is **2/36**. For 7 the diagonal has six cells: $6/36=1/6$.

## Observed results: empirical probability

**Stats 2.1, 00:07:58–00:14:29.** In 60 actual rolls of one die, 14 were sixes. The observed share is $14/60\approx0.233$. The fair-die model gives $1/6\approx0.167$. One describes this run. The other describes the model.

For the practice flips T, H, H, T, H, track heads so far divided by flips so far:

| Flip | T | H | H | T | H |
|---|---|---|---|---|---|
| Running share | 0/1 | 1/2 | 2/3 | 2/4 | 3/5 |

Over many repeats the share tends to settle near the underlying probability. This is the **law of large numbers**. It need not get closer after every flip. An informed personal judgement instead of a count or model is **subjective** (00:16:24).

> [!question] Why can’t you divide by the number of different totals?
> The totals are not equally likely. The 36 ordered pairs are.
---

# 46 AND, OR, neither and odds

**Stats 2.2 · 00:00:41–00:06:52 · F1**

Pick one card. Which cards count for “queen **or** red”? Include every queen, every red card, and cards that are both. Count each physical card once.

| One draw | Red | Black | Total |
|---|---|---|---|
| Queen | 2 | 2 | 4 |
| Not a queen | 24 | 24 | 48 |
| Total | 26 | 26 | 52 |

| Question | What to count | Working |
|---|---|---|
| Queen **and** red | The cell where both meet | $2/52$ |
| Queen **or** red | The queen row and red column, counting their overlap once | $(4+26-2)/52=28/52$ |
| **Neither** | Outside both groups | $1-28/52=24/52$ |
| **Not** a queen | Everyone outside the queen row | $1-4/52=48/52$ |

**Why subtract 2?** Counting all 4 queens has already included the two red queens. Adding 26 red cards includes them again. Subtracting 2 leaves them in the answer once.

In F1, $A\cap B$ means both (**intersection**). $A\cup B$ means either or both (**union**). $A'$ means not A (**complement**).

## When is there nothing to subtract?

**Stats 2.2, 00:05:36–00:07:03 · Practice 24, Q3.** Under 21 and over 65 cannot happen together. The groups are **mutually exclusive**. Add $0.28+0.12=0.40$, not 0.48. Together they do not include everyone. Red and black cards do: they are **collectively exhaustive**.

## Odds are a comparison, not a percentage

**Stats 2.2, 00:15:29–00:16:33 · Practice 24, Q8.** Three to one **against** means three losing parts and one winning part. The probability of winning is $1/(3+1)=0.25$. In the lecture’s four-to-one example it is $1/(4+1)=0.20$.

To go back, compare winning with losing: odds **for** are $0.20/0.80=1/4$. Odds **against** are $0.80/0.20=4/1$.

> [!question] How can you check “neither” without another formula?
> Look directly at the not-a-queen and black cell: 24 of 52.
---

# 47 Given, both and independence

**Stats 2.2 · 00:07:57–00:15:24 · Practice 24, Q5–6 · F1**

Read $P(A\mid B)$ as “the chance of A **given B**”. The vertical bar is a reminder to shrink the group. Keep just B. Then ask what share of that group is also A.

## I know both. How do I find the conditional share?

The overlap is 0.12 of everyone. Group B is 0.40 of everyone. You want the share **within B**, so divide the smaller share by the group you kept.

$$P(A\mid B)=\frac{P(A\cap B)}{P(B)}=\frac{0.12}{0.40}=0.30$$

**Answer:** 30% of B also belong to A. The 12% and 30% refer to the same overlap, measured against different groups.

## I know the conditional share. How do I get back to everyone?

**Stats 2.2, 00:13:12 · Practice 24, Q6.** 60% of customers shop online. **Of those**, 25% use a phone. How many do both, as a share of all customers?

```text
All customers
    └── online: 0.60 of all
            └── phone: 0.25 of the online group
```

Take a quarter of the 60%: $0.60(0.25)=0.15$. **15% of all customers** shop online using a phone. For both, multiply the chance of reaching the group by the chance inside that group.

## Can I just multiply the two overall probabilities?

**Stats 2.2, 00:17:14–00:20:09 · Practice 24, Q7 and Q9.** Only if the events are **independent**: learning one happened does not change the chance of the other.

| Test with the supplied values | Result |
|---|---|
| If independent, what would both be? | $0.5(0.4)=0.20$ |
| What does the question actually give? | 0.30 |
| Compare | Different, so **not independent**. |

Two **independent** pumps each fail with probability 0.1. Both fail with probability $0.1(0.1)=0.01$. A shared cause of failure would make that independence assumption questionable.

> [!question] “Of those online, 25% use a phone.” Is that 25% of all customers?
> No. It applies only to the online group. The share of everyone doing both is 15%.
---

# 48 Read a two-way table

**Stats 2.3 · 00:00:06–00:06:26 · Worksheet MBA contingency table · F1**

When you read **“given that”**, cover the rest of the table. The total for the group still visible goes underneath the fraction. This one choice changes the answer even when the cell stays the same.

| MBA programme | Low | Medium | High | Total |
|---|---|---|---|---|
| Full time | 210 | 20 | 5 | 235 |
| Part time | 64 | 17 | 7 | 88 |
| Executive | 6 | 16 | 15 | 37 |
| **Total** | **280** | **53** | **27** | **360** |

| Wording | Who is eligible? | Answer |
|---|---|---|
| High engagement (marginal) | All graduates | $27/360=7.5\%$ |
| Executive **and** high (joint) | All graduates | $15/360\approx4.17\%$ |
| High **given executive** | Only the executive row | $15/37\approx40.54\%$ |
| Executive **given high** | Only the high column | $15/27\approx55.56\%$ |

## How to find those numbers yourself

**Stats 2.3, 00:01:46–00:06:51 · Practice 25, Q2–8.** The inside cells count people with both labels. The numbers along the edges are totals. Draw a line before the total column so you do not count it twice.

1. Read across Executive: $6+16+15=37$.
2. Read down High: $5+7+15=27$.
3. The two lines meet at **15**. That is the count that belongs to both.
4. Check the grand total using either edge: $235+88+37=360$ and $280+53+27=360$.

**To turn the whole table into relative frequencies**, divide each count by 360. For instance, the full-time and low cell becomes $210/360$. To find the low share **among full-time students**, instead divide by 235.

**Does knowing the programme matter?** Stats 2.2, 00:17:14. High engagement is about 40.54% among executives but 7.5% overall. Those differ, so the two events are not independent.

**Missing cells?** For counts only, go to page 49. Given a conditional fraction, go to page 50.

> [!question] Why does reversing “given” change 15/37 into 15/27?
> The overlap is still 15. You changed which row or column you kept.
---

# 49 Complete a table from counts

**Practice 25, Q11–12 · Stats 2.3, 00:00:06–00:03:38 · F1**

A café has 100 customers. Of the 60 who come in the morning, 45 buy coffee. Another 15 buy coffee in the afternoon. Compare coffee purchases overall and **given afternoon**. Test independence for coffee and morning.

## Put each number where it belongs

| Visit | Coffee | No coffee | Total |
|---|---|---|---|
| Morning | 45 | ? | 60 |
| Afternoon | 15 | ? | ? |
| Total | ? | ? | 100 |

The 45 are **part of** the 60. Do not add them to 60. Fill one row or column at a time.

| Blank | What is left to count? | Result |
|---|---|---|
| Afternoon total | Everyone except the morning group | $100-60=40$ |
| Morning, no coffee | Morning total less morning coffee | $60-45=15$ |
| Afternoon, no coffee | Afternoon total less afternoon coffee | $40-15=25$ |
| Coffee total | Both times together | $45+15=60$ |
| No coffee total | Both times together | $15+25=40$ |

| Visit | Coffee | No coffee | Total |
|---|---|---|---|
| Morning | 45 | 15 | 60 |
| Afternoon | 15 | 25 | 40 |
| Total | 60 | 40 | 100 |

**Stats 2.3 · 00:03:38–00:06:26.** Out of everyone, $60/100=0.60$ buy coffee. Among afternoon customers only, $15/40=0.375$. Exclude morning visitors.

**Stats 2.2 · 00:17:14.** Among morning visitors $45/60=0.75$ buy coffee. That differs from 0.60 overall. **The events are not independent.**

## What if the inputs are percentages?

**Stats 2.2, 00:03:07, 00:07:57 and 00:17:14 · Practice 24, Q12.** 40% work remotely, 25% are managers and 10% are remote managers.

| Ask | Working | Answer |
|---|---|---|
| Remote or manager? | $0.40+0.25-0.10$ | 55% |
| Remote given manager? | $0.10/0.25$ | 40% |

**Independent:** managers and staff overall have the same 40% remote rate (00:17:14).

> [!question] Why is afternoon coffee 15 out of 40, not 100?
> The afternoon condition removes all 60 morning visitors.
---

# 50 Complete a table from a given probability

**Stats 2.2, 00:13:12 and Stats 2.3, 00:02:32, 00:05:30–00:06:26**

The café table on page 49 uses subtraction. Here the missing count comes from a **given probability**. These are the lecture’s MBA counts with cells covered up to practise the reverse question.

## Which total belongs underneath?

Of the executive graduates, $15/37$ have high engagement. There are 37 executive graduates. Start by looking at that row alone.

| MBA programme | Low | Medium | High | Total |
|---|---|---|---|---|
| Full time | 210 | 20 | 5 | 235 |
| Part time | 64 | 17 | ? | ? |
| Executive | ? | 16 | ? | 37 |
| Total | ? | 53 | 27 | 360 |

**Read the words after “given”.** In $P(\text{high}\mid\text{executive})$, only executives are eligible. The denominator is **37**, not the high column’s 27 and not the grand total of 360.

| Find this cell | What calculation fills it? | Count |
|---|---|---|
| Executive and high | $37(15/37)$ | **15** |
| Executive and low | $37-16-15$ | **6** |
| Part time and high | $27-5-15$ | **7** |
| Part-time total | $64+17+7$ | **88** |
| Low total | $210+64+6$ | **280** |

**Reverse the question.** Given high engagement, what share are executive graduates? Keep the same cell, 15. Now use the high column. The answer is $15/27$, not $15/37$.

## When can I stop?

Suppose you know only the executive row total, 37, and the medium count, 16. Low and high together must make **21**. That does not tell you how to split 21. Write what is fixed and leave the individual cells unresolved unless another condition determines them.

## Check independence in the café table on page 49

**Stats 2.2, 00:17:14 and 00:18:49 · Practice 25, Q12**

In the café question, $P(\text{coffee})=60/100$ and $P(\text{morning})=60/100$. If the events were independent, both would occur with probability $0.6(0.6)=0.36$. The actual joint share is $45/100=0.45$. The two numbers differ, so the events are not independent.

> [!question] Only 21 people are left across two blanks. Can I split them?
> Not yet. Find another condition or leave the split open.
---

# 51 Build and read a probability tree

**Stats 2.3 · 00:07:23–00:11:20 · Practice 25, Q9–10**

Of 44 funds, 21 are bond funds and 23 are stock funds. Each also has a low, medium or high expense ratio. A tree shows the same counts as a table, one decision at a time.

| Fund | Low | Medium | High | Total |
|---|---|---|---|---|
| Bond | 11 | 7 | 3 | 21 |
| Stock | 3 | 9 | 11 | 23 |
| Total | 14 | 16 | 14 | 44 |

## Which group belongs below the line?

At the first fork all 44 funds are possible. At the next fork you already know the type. After Stock, the denominator must be **23**. After Bond it must be **21**.

```text
                       Low 11/21     → 11/44
           Bond 21/44 ─Medium 7/21   →  7/44
          /            High 3/21     →  3/44
 44 funds
          \            Low 3/23      →  3/44
           Stock 23/44─Medium 9/23   →  9/44
                       High 11/23    → 11/44
```

## Follow one path for AND

**Stats 2.2, 00:13:12 · Practice 25, Q9.** What is the chance of a stock fund **and** medium expenses? Follow Stock, then Medium. Multiply along that path:

$$\frac{23}{44}\times\frac{9}{23}=\frac{9}{44}$$

The 23s cancel. That leaves the 9 medium stock funds out of all 44. If the question had said “medium **given stock**”, you would already be at the second fork. Use $9/23$ alone.

## Add separate paths to the same result

**Stats 2.2, 00:05:36; Stats 2.3, 00:09:45.** Low expenses can happen through Bond or Stock, never both on one pick. Add the two completed paths: $11/44+3/44=14/44$. This agrees with the Low column total.

**Check only:** branches leaving Stock must cover all stock funds. $(3+9+11)/23=1$.

> [!question] Do you add 21/44 to 11/21 to get bond and low?
> No. Multiply along one path: (21/44) times (11/21) gives 11/44.
---

# 52 Bayes: reverse a probability

## They give one direction and ask for the other

**Stats 2.4 · 00:00:03–00:02:30, 00:02:45–00:09:17 · F1, Bayes**

A test is positive for 96% of people who are pregnant. The question asks: **of those who test positive, how many are pregnant?** The first percentage starts inside the pregnant group. The question starts inside the positive group.

Use the lecture’s group of 1,000. Ten per cent are pregnant. A positive result occurs in 5% of the other group.

| Start with | People | Positive | Negative |
|---|---|---|---|
| Pregnant | 100 | $0.96(100)=96$ | 4 |
| Not pregnant | 900 | $0.05(900)=45$ | 855 |
| Total | 1,000 | **141** | 859 |

Keep only the positive column. **$96/141\approx68.1\%$**. Even a small false-positive rate contributes 45 people because the second group is nine times as large.

## Where did 141 come from?

**Stats 2.4, 00:03:51–00:09:17.** Before the test, $100/1000=0.10$ are pregnant. That starting probability is the **prior**. Split the people by pregnancy first because those are the groups the test rates refer to.

```text
                                    96 positive  ← keep
              100 pregnant ────────
             /                       4 negative
      1,000
             \                      45 positive  ← keep
              900 not pregnant ────
                                   855 negative
```

The test result is positive. Cross out both negative branches. The two remaining groups contain $96+45=141$ people. Only 96 are pregnant. The updated probability, $96/141$, is the **posterior**.

## Match the counts to the formula on F1

**Stats 2.4, 00:07:20–00:09:17.** Let A mean pregnant and B mean positive. The numerator is one completed path. The denominator includes **every** path to a positive result.

| F1 part | Which people? | Share of all 1,000 |
|---|---|---|
| $P(B\mid A)P(A)$ | Pregnant and positive | $0.96(0.10)=0.096$ |
| Other positive path | Not pregnant and positive | $0.05(0.90)=0.045$ |
| $P(B)$ | All positives | $0.096+0.045=0.141$ |

Divide $0.096/0.141$. It gives the same answer as $96/141$. Use either the counts or the formula unless the question asks for both.

> [!question] Would 96/100 answer the question?
> No. That asks how many pregnant people test positive. We already know the result is positive.
---

# 53 Bayes when no counts are given

**Stats 2.4 · 00:07:20–00:09:40 · F1**

When the question asks for the source of an observed result, identify two things: **which result is known** and **which source you want**. Write them down before using the percentages.

**Sample 3(d) · Revision 01:51:19. Machine parts.** Machine A makes half the parts. Of its parts, 6% are defective. Overall 4% are defective. Let D mean defective.

| What did the words tell you? | Where does it go? |
|---|---|
| A made half the parts. | $P(A)=0.50$ |
| Of the parts A made, 6% were defective. | $P(D\mid A)=0.06$ |
| Of all parts, 4% were defective. | $P(D)=0.04$ |
| The part is defective. Was it made by A? | We want $P(A\mid D)$. |

First find A’s defective parts as a share of **all** production. Multiply $0.50(0.06)=0.03$. Now restrict attention to the defective parts. They make up 0.04 of production.

$$P(A\mid D)=\frac{P(D\mid A)P(A)}{P(D)}=\frac{0.03}{0.04}=0.75$$

**Answer:** A made 75% of the defective parts. That does not mean 75% of A’s parts were defective.

## What if the total result is missing?

**Stats 2.4, 00:10:26–00:13:46 · Practice 26, Q7–8.** A patient has brought a suit. Which hospital treated them? The question gives a different rate for each hospital. Find the share going down each complete path.

| Hospital | Share of patients | Suit rate within hospital | Share of all patients on this path |
|---|---|---|---|
| 1 | 0.50 | 0.001 | $0.50(0.001)=0.0005$ |
| 2 | 0.30 | 0.005 | $0.30(0.005)=0.0015$ |
| 3 | 0.20 | 0.008 | $0.20(0.008)=0.0016$ |

Add all three paths: $0.0005+0.0015+0.0016=0.0036$. Divide the requested path by that total. Hospital 1: $0.0005/0.0036\approx13.89\%$. Hospital 2: $0.0015/0.0036\approx41.67\%$.

> [!question] Why did the machine example not need a second path?
> The question already gave 4% as the overall defective share. That was the entire denominator.
---

# 54 Fraud alerts: reverse a probability

**Stats 2.4 · 00:02:30–00:09:17 · Practice 26, Q13**

One per cent of transactions are fraudulent. The detector flags 99% of frauds and 2% of legitimate transactions. A transaction is flagged. How likely is it to be fraud?

## First make the groups real

The question gives a starting group of 10,000. Put each rate beside the group it applies to. The 99% does **not** apply to all 10,000.

```text
                               flagged: 99% of 100 = 99
              fraud: 100 ──────
            /                  clear: 1
 10,000
            \                  flagged: 2% of 9,900 = 198
              genuine: 9,900 ──
                               clear: 9,702
```

| Step | Question to ask | Count |
|---|---|---|
| 1 | How many transactions are frauds? | $0.01(10000)=100$ |
| 2 | How many are legitimate? | $10000-100=9900$ |
| 3 | How many frauds got flagged? | $0.99(100)=99$ |
| 4 | How many legitimate ones got flagged? | $0.02(9900)=198$ |
| 5 | How many flags altogether? | $99+198=297$ |

## Now narrow the group

The words “a transaction is flagged” mean you can ignore both clear branches. In the remaining 297, only 99 are frauds.

$$P(\text{fraud}\mid\text{flagged})=\frac{99}{297}=\frac13$$

**Answer:** about one in three flagged transactions is fraudulent. Detecting 99% of frauds does not mean 99% of the alerts are frauds. Even a small false-positive rate produces many alerts when the genuine group is much larger.

**Check only · Stats 2.4, 00:07:20.** The probability version uses the same two branches. Their shares are $0.01(0.99)=0.0099$ and $0.99(0.02)=0.0198$. Their sum is 0.0297. Dividing the first by the sum gives the same third.

> [!question] Why does 198 appear only in the denominator?
> Those transactions were flagged, so they are in the reference group. They were legitimate, so they do not count as frauds.
---

# 55 Counting: does order matter?

**Stats 2.4 · 00:14:37–00:17:00 · Worksheet counting · F1**

Draw one box for each choice. Put the number of options **still available** in each box. Multiply those numbers.

```text
Two letters, then four digits. Repeats allowed.
   letter  letter   digit   digit   digit   digit
    [26]    [26]    [10]    [10]    [10]    [10]
```

Each digit can be 0 through 9. Because repeats are allowed, the next digit still has ten choices. That gives $26^2\times10^4=6{,}760{,}000$ labels.

## Three stops, each visited once

**Stats 2.4, 00:17:43–00:18:46.** Visit A, B and C. Pick any of three first. Only two remain, then just one. The count is $3(2)(1)=6$. The notation $3!$ means **3 factorial**, the product from 3 down to 1.

```text
A first:  ABC   ACB
B first:  BAC   BCA
C first:  CAB   CBA
```

## Five customers, only three slots

**Stats 2.4, 00:19:32–00:20:48.** The word “choose” does not decide the method. If ABC changes to BAC, have you changed the answer?

| What matters? | Work it out | Answer |
|---|---|---|
| The order of visits | 5 choices, then 4, then 3. $5(4)(3)=60$. | 60 orders (permutations) |
| Only which customers get visits | Each group occurs in all six orders above. $60/3!=60/6$. | 10 groups (combinations) |

On F1, n is the number available and r the number taken. Here $n=5$ and $r=3$. The ordered count is $5!/(5-3)!$. For groups divide that result by another $3!$.

**Practice 26, Q11.** For chair and secretary from six people, swapping roles changes the result: $6(5)=30$. For a two-person committee the same pair appears twice: $30/2=15$.

> [!question] Why divide by 6 for the customer groups rather than multiply by 6?
> The 60 orders already count each group six times. Removing the repeats makes the count smaller.
---

# 56 Which distribution do I need?

**Stats 3.1, 00:00:00–00:03:02 · Stats 3.2, 00:00:00–00:04:18 · Stats 3.3, 00:08:53**

First finish this sentence on paper: **“X is the …”**. Then ask whether you can list the separate results or whether the answer can fall anywhere along a scale.

| X is the… | What might the answer look like? | Where to start |
|---|---|---|
| Number of heads in three flips | 0, 1, 2 or 3. Nothing between. | Count: page 57 |
| Time until an anaesthetic works | Any time in the stated interval, including part of a minute. | Measurement: page 62 |
| Average of several bottle fills | One number calculated from the whole sample. | Sample mean: page 67 |

A **distribution** tells you how probability is spread over the possible values. Separate, countable values are called **discrete**. A measurement on a continuous scale is called **continuous**.

## What information did they give you?

**Stats 3.1, 00:06:49, 00:13:15, 00:17:08–00:21:07; Stats 3.2, 00:06:18–00:11:02.** Use the information in the question. The units alone do not tell you the shape.

| Clue | What it tells you | Page |
|---|---|---|
| List of values with their chances | The distribution is already given. Read the table or find its mean and variance. | 57–58 |
| Equally likely integers, like a fair die | Discrete uniform. Count possible integers. | 57 |
| A fixed number of independent trials, same chance each time. Count successes. | Binomial. Name the event you are counting. | 59–61 |
| Constant density between two limits | Continuous uniform. Compare widths. | 62 |
| Normal or Gaussian, with a mean and standard deviation | Draw the bell and mark the required area. | 63–65 |

**Check the requested output.** A probability is between 0 and 1. An expected count is an average and can exceed 1. A cut-off score is in the original units. A question asking “what score?” is not finished when you have a probability.

> [!question] Do a fair die and a uniform waiting time use the same denominator?
> No. Count the die faces. For the waiting time, measure the width of the interval.
---

# 57 Exact chance or running total?

**Stats 3.1 · 00:00:00–00:08:04 · F1, Distributions**

Flip three coins and count heads. The outcome HTH becomes the number 2. A **random variable** gives one number to each outcome. Different outcomes can share a number: HHT, HTH and THH all give 2.

## Exactly one is different from up to one

| Heads x | Outcomes | Exactly x | At most x |
|---|---|---|---|
| 0 | TTT | 1/8 | 1/8 |
| 1 | HTT, THT, TTH | 3/8 | 4/8 |
| 2 | HHT, HTH, THH | 3/8 | 7/8 |
| 3 | HHH | 1/8 | 8/8 |

The lecture calls the **exact** column the discrete PDF. Its entries must be non-negative and add to 1. The **cumulative distribution function** (CDF) is the running total $F(x)=P(X\le x)$.

> [!tip] “Could this be a CDF?” · Stats 3.1, 00:06:49
> Trace it from left to right. It starts at 0 below all possible values, never falls, stays between 0 and 1, and reaches 1 here because the coin count has a maximum. For a normal curve it approaches 1 instead. Flat gaps are fine. A downward step would mean adding a negative probability. Do **not** add the CDF column to check for 1.

## Read the row for two heads

**Stats 3.1, 00:05:20–00:08:04 · Practice 28, Q2–3.** The capital X names what you count. A small x is a possible answer. The row marked 2 contains three outcomes, so $P(X=2)=3/8$.

For $P(X\le2)$, the symbol means “less than **or equal to**”. Include the rows for 0, 1 and 2. Add $1/8+3/8+3/8=7/8$. That is why the last two columns disagree.

**Spot an impossible list:** someone assigns 0.5, 0.4 and 0.3 to three separate outcomes. Their sum is 1.2. That is more than all the probability available.

## When every integer is equally likely

**Discrete uniform** (Stats 3.1, 00:13:15–00:17:08; Practice 28, Q5–6). A fair die has $6-1+1=6$ equally likely integers. $P(X\le4)=4/6$. The mean is $(1+6)/2=3.5$ and the standard deviation is $\sqrt{(6^2-1)/12}\approx1.71$. The extra 1 in the count includes both endpoints.

For the die, write 1, 2, 3, 4, 5, 6. The first four meet “at most 4”. Exactly 4 would pick just **one** face, not four.

> [!question] Which column should you add to check the total is 1?
> Add the exact chances. The last running total already includes every row.
---

# 58 Mean and variance from chances

**Stats 3.1 · 00:08:04–00:13:15 · Practice 28, Q4 · F1**

The possible values are 0, 1 and 2. Their probabilities are 0.2, 0.5 and 0.3. Find the **expected value** and **variance**. The values do not turn up equally often, so do not just add 0, 1 and 2 and divide by three.

## First pass: what is the long-run average?

Weight each value by how often it occurs. For each row, ask “what is this value times its chance?”

| Value x | Chance p | Contribution to the average |
|---|---|---|
| 0 | 0.2 | $0(0.2)=0$ |
| 1 | 0.5 | $1(0.5)=0.5$ |
| 2 | 0.3 | $2(0.3)=0.6$ |
| Total | $0.2+0.5+0.3=1$ | $0+0.5+0.6=1.1$ |

**Expected value:** $E(X)=\mu=1.1$. Do not divide again. The weights already add to 1. An average of 1.1 is possible even though no single result equals 1.1.

## Second pass: how far do values spread around 1.1?

**Stats 3.1, 00:10:18–00:13:15.** Keep the same probabilities. This time the quantity you average is the **squared distance from 1.1**. Complete the first table before attempting this one.

| x | Subtract the mean | Square the whole gap | Multiply by the original chance |
|---|---|---|---|
| 0 | $0-1.1=-1.1$ | $(-1.1)^2=1.21$ | $1.21(0.2)=0.242$ |
| 1 | $1-1.1=-0.1$ | $(-0.1)^2=0.01$ | $0.01(0.5)=0.005$ |
| 2 | $2-1.1=0.9$ | $0.9^2=0.81$ | $0.81(0.3)=0.243$ |

**Variance:** add the last column, $0.242+0.005+0.243=0.490$.

**Standard deviation:** if asked for it, take the square root, $\sqrt{0.49}=0.7$. Do not square the probability with the gap.

**Which denominator?** This is a distribution of possible values. To find the spread of an observed sample instead, see page 66.

> [!question] Why did the row with value 0 contribute 0.242 to variance?
> Zero is 1.1 away from the mean. Its squared distance is not zero.
---

# 59 Binomial: what counts as success?

**Stats 3.1 · 00:17:08–00:23:30 · Practice 28, Q10 · F2**

A delivery is late 30% of the time. Five deliveries are independent. What is the probability that **exactly one** arrives late?

One delivery has two outcomes for this question: late or not late. A single yes-or-no trial is a **Bernoulli trial**. The word **success** means the event you chose to count, even when it is something you would rather avoid.

| Write this first | What it means | Here |
|---|---|---|
| X | The number counted | Number of late deliveries |
| n | How many trials? | 5 |
| $\pi$ | Chance of success on one trial | 0.30 |
| $1-\pi$ | Chance of the other outcome | $1-0.30=0.70$ |
| x | How many successes do you want? | 1 |
| $n-x$ | How many must be on time? | $5-1=4$ |

## Why does the formula have three factors?

**Stats 3.1, 00:21:07–00:23:30.** First take one order: late, then on time four times. Write L for late and O for on time. Since the deliveries are independent, multiply the probabilities along that row.

```text
L O O O O    0.30 × 0.70 × 0.70 × 0.70 × 0.70
O L O O O
O O L O O    One L in each row. Five possible positions.
O O O L O
O O O O L
```

Each row has probability $0.30(0.70)^4=0.30(0.2401)=0.07203$. The question never said it had to be the **first** delivery. All five rows count, and they cannot happen together.

$$P(X=1)=5(0.30)^1(0.70)^4=0.36015$$

**Answer:** 36.015%. On F2, the first factor counts the possible positions. The second covers the late deliveries. The third covers all the others.

Use the **binomial** model for a fixed number of independent trials with the same success probability each time. See page 60 for two successes, where the number of positions takes more working.

> [!question] If you use just 0.30, what have you left out?
> That is one delivery’s chance of being late. It says nothing about the other four or which one was late.
---

# 60 Exactly x or the expected count?

**Stats 3.1 · 00:17:08, 00:19:44, 00:26:20 · F2, Binomial**

Let X count late cars. The trials are independent. Here $\pi$ means probability per car, not the circle constant. For the meaning of each factor see page 59.

## Exactly two late cars

**Stats 3.1 · 00:24:30–00:26:20 · Oil change shop**

There are 12 cars, each late with probability 0.10. Exactly 2 late means the other **10** must be on time.

| Part of the formula | Why it is there | Value |
|---|---|---|
| $\dfrac{12!}{2!10!}$ | Which two cars were late? | 66 |
| $0.10^2$ | Both chosen cars late | 0.01 |
| $0.90^{10}$ | All ten others on time | $\approx0.34868$ |

Multiply the three factors: **$P(X=2)=66(0.01)(0.90)^{10}\approx0.2301$**.

## Where did 66 come from?

**Stats 2.4, 00:19:32; Stats 3.1, 00:21:07–00:23:30.** Choose two of the 12 positions. There are 12 choices then 11. Choosing car A then car B marks the same pair as B then A. Divide by 2 to remove that double count.

$$\frac{12!}{2!10!}=\frac{12(11)}{2(1)}=\frac{132}{2}=66$$

**Check the units.** The 0.2301 above is a probability. It is the chance of two late cars, not the average number of late cars.

## Same cars, different question

**Stats 3.1, 00:23:00–00:26:20 · Practice 28, Q11 · F2.** If the question asks for an average or a spread, there is no target count x to plug in.

| Asked for | Put the numbers in | Answer |
|---|---|---|
| Expected number late | $n\pi=12(0.10)$ | 1.2 cars |
| Variance | $n\pi(1-\pi)=12(0.10)(0.90)$ | 1.08 |
| Standard deviation | $\sqrt{1.08}$ | About 1.039 cars |

## Same method, exam wording

**Sample 4(a) · Revision 01:59:52–02:03:31**

Ten customers, 20% chance each pays by Amex. Mean $n\pi=10(0.2)=2$ customers. Standard deviation $\sqrt{n\pi(1-\pi)}=\sqrt{10(0.2)(0.8)}\approx1.265$ customers. These are counts, not the chance of exactly two.

> [!question] Why is the exponent on 0.90 equal to 10?
> Exactly two late out of twelve leaves ten cars that must be on time.
---

# 61 At least, at most and more than

**Stats 3.1 · 00:27:06–00:30:28 · Practice 28, Q8–9 and Q12**

Four patients are selected independently. Each has probability 0.2 of being uninsured. X counts the uninsured patients. **At least two** means the acceptable counts are 2, 3 and 4. Write these down before using the calculator.

## Fill one row at a time

For exactly 2, choose two of four positions: $4(3)/2=6$. Multiply by $0.2^2$ for two uninsured and $0.8^2$ for the others. That gives $6(0.04)(0.64)=0.1536$.

| x | Exact calculation | Exactly x | Up to and including x |
|---|---|---|---|
| 0 | $0.8^4$ | 0.4096 | 0.4096 |
| 1 | $4(0.2)(0.8)^3$ | 0.4096 | 0.8192 |
| 2 | $6(0.2)^2(0.8)^2$ | 0.1536 | 0.9728 |
| 3 | $4(0.2)^3(0.8)$ | 0.0256 | 0.9984 |
| 4 | $0.2^4$ | 0.0016 | 1.0000 |

The last column is $F(x)$. Start with the first exact value. Add each new exact value to the total above. For example, $0.8192+0.1536=0.9728$.

## Does the boundary count?

| Wording | Keep these counts | Probability |
|---|---|---|
| Fewer than 2 | 0, 1 | $F(1)=0.8192$ |
| At most 2 | 0, 1, 2 | $F(2)=0.9728$ |
| More than 2 | 3, 4 | $1-F(2)=0.0272$ |
| At least 2 | 2, 3, 4 | $1-F(1)=0.1808$ |
| Anything except 2 | 0, 1, 3, 4 | $1-0.1536=0.8464$ |

**Why subtract at 1?** The complement of “at least 2” is “fewer than 2”. Cross out only 0 and 1. Subtracting $F(2)$ instead would discard exactly 2 as well.

**Check only:** the rows you wanted add to $0.1536+0.0256+0.0016=0.1808$. For at least 3, only the last two rows count: $0.0256+0.0016=0.0272$.

> [!question] Does “more than two” keep the row for exactly two?
> No. “At least two” keeps it. “More than two” starts with three.
---

# 62 Uniform: find the area

**Stats 3.2 · 00:00:00–00:06:18 · F2, Continuous Uniform and Normal**

With a continuous measurement, probability is **area**, not height. One exact point has zero width and hence zero probability. A density can rise above 1; its total area must still be 1. The CDF gives all the area up to the chosen point.

## Uniform between two limits

**Stats 3.2 · 00:06:18–00:09:43**

The anaesthetic takes between 15 and 30 minutes. The density is flat. How much of the full width belongs to the interval from 20 to 25?

```text
 15          20          25          30   minutes
  ┌───────────┬───────────┬───────────┐
  │           │███████████│           │
  └───────────┴───────────┴───────────┘
              5 minutes out of 15
```

$P(20\le X\le25)=(25-20)/(30-15)=1/3$. The mean is the midpoint, 22.5 minutes. The standard deviation is $\sqrt{15^2/12}\approx4.33$ minutes. Unlike the die, you are measuring a length, so there is no extra 1.

## What if the question asks for the height?

**Stats 3.2, 00:06:18–00:09:43 · Practice 29, Q3.** This time X is uniform from 0 to 10 minutes. “Uniform” tells you the density has the same height everywhere inside. The whole rectangle must have area 1.

| Ask | Reason | Result |
|---|---|---|
| Full width? | End minus start | $10-0=10$ |
| Ten times what gives 1? | Width times height gives area | Height $=1/10=0.1$ |
| Width from 2 to 5? | End minus start | $5-2=3$ |
| Area from 2 to 5? | Multiply that width by the height | $3(0.1)=0.3$ |

**Answer:** $P(2\le X\le5)=0.3$. The height 0.1 describes the density. The area 0.3 is the probability asked for.

**Why not four values, 2, 3, 4, 5?** That would count integers. Here you are measuring elapsed time, including every fraction of a minute between the endpoints. The width is three minutes.

**At a single point:** a single instant has no width. In this continuous model, including or excluding the endpoints leaves the area unchanged. In a count question on page 61, deleting the boundary can change the answer.

> [!question] Can a density be taller than 1?
> Yes. Total area must equal 1. The height alone is not a probability.
---

# 63 Normal curve: what does z mean?

**Stats 3.2 · 00:09:43–00:18:46 · Practice 29, Q6 and Q12**

Exam scores have mean 70 and standard deviation 10. A student scores 85. How far above the centre is that?

The raw difference is $85-70=15$ marks. One standard deviation is 10 marks. **How many tens fit into 15?** One and a half. The score is 1.5 standard deviations above the mean. This number is its **z-score**.

$$z=\frac{x-\mu}{\sigma}=\frac{85-70}{10}=\frac{15}{10}=1.5$$

Here x is the score, $\mu$ the population mean, and $\sigma$ the population standard deviation. The standard normal uses the same shape with centre 0 and standard deviation 1.

```text
Score              60          70          80     85
                    ├───────────┼───────────┤      │
z                  −1           0          +1    +1.5
                    └─ area from 60 to 80 ──┘
```

## Shade between two scores

**Stats 3.2, 00:15:45–00:18:46 · Practice 29, Q12.** What proportion score between 60 and 80? Mark **both** boundaries before looking up an area.

| Score | Distance from 70 | Divide by 10 | Position |
|---|---|---|---|
| 60 | $60-70=-10$ | $-10/10=-1$ | Left |
| 70 | 0 | $0/10=0$ | Centre |
| 80 | $80-70=10$ | $10/10=1$ | Right |

The bell is symmetric. From the centre to 1, the lecture’s type of z-table gives 0.3413 (Practice 29, Q12). The other half of this strip has the same area. Add $0.3413+0.3413=0.6826$. **About 68%** score between 60 and 80.

**2024 question · same symmetry.** Mean zero and $P(X>0.1)=0.05$ for a normal X. The left tail below −0.1 is also 0.05. Between them: $1-0.05-0.05=0.90$. The endpoints must be equally far from the mean.

For the area below or above a score see page 64. For a percentage turned back into a score see page 65.

> [!question] Does z = 1.5 mean the probability is 1.5?
> No. It is a position. Read or calculate the area on the requested side.
---

# 64 Read z-tables and recover a score

**Stats 3.2 · 00:14:11–00:18:46, 00:19:51–00:21:37**

First read the title on the table. A table that starts at the centre gives just the part between 0 and z. A cumulative table gives everything from the far left. F2 gives selected cut-offs, not the full table used here.

## John scored 86. What fraction scored below him?

The mean is 75 and the standard deviation is 7. The gap is $86-75=11$. How many sevens fit into 11? $z=11/7\approx1.57$.

```text
       all of this         plus this
        0.5000               0.4418
 ─────────────────────┬─────────────────┬──────────
                    mean               John
                    z = 0             z = 1.57
```

| Table in front of you | What to do | Below John |
|---|---|---|
| Area between 0 and z | Add the whole left half to 0.4418. | 0.9418 |
| Area from the far left | Read 0.9418 directly. Do not add half. | 0.9418 |

**Answer:** about 94% scored below John. Check: his score is above the mean, so the shaded area should exceed half.

## What fraction scored at least 65?

**Stats 3.2, 00:20:38–00:21:37.** Same distribution. Now $z=(65-75)/7\approx-1.43$. The cut-off is left of centre and you want the **right** side.

| Start with | Calculation |
|---|---|
| Area between −1.43 and zero | $0.4236+0.5000=0.9236$ |
| Cumulative area to the left | $1-0.0764=0.9236$ |

**Answer:** about 92.36%. A negative z tells you which side of the centre the score lies on. It does not tell you which side to shade.

## If the question gives the area and wants the score

**Stats 3.2, 00:21:37 · Practice 29, Q8.** Mean 70, standard deviation 10. The 90th percentile has 10% above it. F2 gives $z=1.282$. Start at 70 and go $1.282(10)$ higher. **Score = 82.82**. On page 65 the middle 90% uses a different cut-off because 5% lies on each side.

> [!question] Is the chance of scoring at least 65 above or below half?
> Above. The cut-off is below the mean of 75.
---

# 65 Percentiles and middle areas

## Is it the middle 90% or the 90th percentile?

**Stats 3.2, 00:15:45–00:19:16 and 00:21:37; Revision 02:05:41–02:07:50 · F2**

| What is shaded? | What remains on the right? | Which z? |
|---|---|---|
| Middle 90% | 5% on each side | Two cut-offs, −1.645 and 1.645 |
| Lowest 90% | 10% on the right | One cut-off, 1.282 |

![[afods43-normal.svg|410]]

## Turn the position back into marks

**Stats 3.2, 00:21:37–00:21:51 · Practice 29, Q8.** Scores have mean 70 and standard deviation 10. Find the 90th percentile.

1. The top $100-90=10\%$ is above the cut. Find 0.10 in the **right-tail** column of F2. Read across to 1.282.
2. Each standard deviation is 10 marks. The cut is $1.282(10)=12.82$ marks above the mean.
3. Start at 70 and add 12.82. **The score is 82.82.**

**Why not 1.645?** That leaves only 5% above the cut. Use it for the two ends of the middle 90%, as in the sample-mean question on page 69.

## Top 1%: which table column?

**Stats 3.2, 00:18:46 · F2, first table.** For the **top 1%**, find 0.01 in the right-tail column. Read $z=2.326$. If the larger lecture table measures from the centre, look for $0.50-0.01=0.49$ instead. The two tables describe the same cut-off.

```text
left half               right half
     0.50              0.49          0.01
 ────────────────┬─────────────────┬─────
                 0               2.326
```

**Check only:** the upper 1% starts farther right than the upper 10%. So its cut-off must be larger than 1.282.

> [!question] Where does the missing 10% go for the middle 90%?
> Half on the left and half on the right. Look for 5% in one tail.
---

# 66 Population, sample and estimate

**Stats 3.3 · 00:00:01–00:04:50 · Practice 30, Q1–4**

A sample contains 60 patients. Eighteen are uninsured. What share of the sample is uninsured, and what can that tell you about patients more widely?

| Word | Meaning in this question |
|---|---|
| Population | All the patients you want to know about. |
| Sample | The 60 patients you actually observed. |
| Parameter | The true uninsured proportion in the population. It is not given. |
| Statistic | A number calculated from the sample. Here $p=18/60=0.30$. |

**Answer:** 30% of the sample are uninsured. This is an estimate of the population proportion. It does not establish that exactly 30% of the whole population are uninsured.

The **estimator** is the rule: uninsured count divided by sample size. The **estimate** is the result of applying it: 0.30. Sampling error is the estimate minus the true value. You cannot calculate that difference here because the true value is unknown.

## What if I have measurements, not a count?

**Stats 3.3, 00:03:42–00:04:50; Stats 1.3, 00:13:50–00:18:24 · Practice 30, Q4.** The sample is 2, 4, 6. Find its standard deviation s. Start with the sample average, written $\bar x$.

$$\bar x=(2+4+6)/3=12/3=4$$

| Observation | Gap from 4 | Square the gap |
|---|---|---|
| 2 | $2-4=-2$ | $(-2)^2=4$ |
| 4 | $4-4=0$ | 0 |
| 6 | $6-4=2$ | $2^2=4$ |
| Total | 0 | 8 |

There are three observations. For the **sample variance** divide the squared-gap total by $n-1=3-1=2$. So $s^2=8/2=4$. For the requested **sample standard deviation**, take the square root: $s=\sqrt4=2$.

This describes how spread out the three **observations** are. How much the **average** changes across samples is a different question, on page 67.

> [!question] Does a sample average of 510 mean the population average is exactly 510?
> No. Another sample from the same population can have a different average.
---

# 67 Standard deviation or standard error?

**Stats 3.3 · 00:00:01–00:03:12, 00:08:53–00:11:07 · Practice 30, Q5–6 · F2**

Imagine taking five measurements, writing down their average, then doing the same thing again with another five. Which values go into the graph?

```text
Sample 1       •   •   •   •   •    →    one average
Sample 2       •   •   •   •   •    →    one average
Sample 3       •   •   •   •   •    →    one average
                 measurements           sample means
```

If you plot the averages, one point stands for an entire sample. The distribution of those averages is the **sampling distribution of the mean**. Its spread is called the **standard error of the mean**.

| What is being measured? | Which spread? |
|---|---|
| One observation | Population standard deviation $\sigma$ |
| Average of n independent observations from that population | Standard error $\sigma/\sqrt n$ |

## A population has standard deviation 86.8

**Stats 3.3, 00:09:04–00:11:07 · Practice 30, Q5.** Compare averages of 5 with averages of 20. The population stays the same. The size of each sample changes.

| Step | Five observations | Twenty observations |
|---|---|---|
| How many in one average? | $n=5$ | $n=20$ |
| Take the square root first | $\sqrt5\approx2.236$ | $\sqrt{20}\approx4.472$ |
| Divide using the unrounded root | $86.8/\sqrt5$ | $86.8/\sqrt{20}$ |
| Standard error | **38.82** | **19.41** |

**Why did it halve?** The sample size grew by a factor of four. The square root only doubled. Dividing the same 86.8 by twice as much halves the result.

**Avoid two slips.** Do not divide by 20 instead of its square root. Do not change the spread of the original observations. That is still 86.8.

**Check only:** for one observation, $86.8/\sqrt1=86.8$. A sample of one has exactly the same spread as one reading.

> [!question] In repeated samples of five, is n the number of samples you collected?
> No. It is the number of measurements inside each average, here 5.
---

# 68 A 95% range for bottle fills

**Stats 3.3 · 00:13:15–00:15:40 · Practice 30, Q7 and Q11 · F2**

The lecture’s bottle process has mean **505 ml** and standard deviation **1.2 ml**. Using the lecture’s normal model, what range contains the middle 95% of averages of **nine** bottles?

## What stays fixed, and what changes?

The centre is 505 ml whether you look at one bottle or nine together. Averages vary less than individual measurements. So first change the **spread**, not the centre.

| Step | Ask yourself | Working |
|---|---|---|
| 1 | How many bottles go into one average? | $n=9$ |
| 2 | What is the square root of 9? | 3 |
| 3 | How far do the averages typically spread? | $1.2/3=0.4$ ml |
| 4 | How much is outside the middle 95%? | $100-95=5\%$, or 2.5% per tail |
| 5 | Which z leaves 0.025 above it? | F2 gives 1.96 |
| 6 | How many ml from the centre to one end? | $1.96(0.4)=0.784$ ml |

Subtract once and add once. The symbol $\pm$ is shorthand for doing **both**.

```text
         505 − 0.784           505          505 + 0.784
             504.216 ├──────────┼──────────┤ 505.784 ml
          2.5%             middle 95%             2.5%
```

**Write:** the middle 95% of nine-bottle averages lie between about **504.2 ml and 505.8 ml**. This is not a range for the nine individual bottles.

## Change only the sample size

**Stats 3.3, 00:13:52–00:15:40 · Practice 30, Q11.** Keep the same 95% and the same centre. Compare the lecture’s first two cases with the practice question.

| Average of… | Spread | Distance to each end | Range, ml |
|---|---|---|---|
| 1 bottle | $1.2/1=1.2$ | $1.96(1.2)=2.352$ | 502.648 to 507.352 |
| 4 bottles | $1.2/2=0.6$ | $1.96(0.6)=1.176$ | 503.824 to 506.176 |
| 9 bottles | $1.2/3=0.4$ | $1.96(0.4)=0.784$ | 504.216 to 505.784 |

> [!question] Which of the three ranges should be narrowest?
> The nine-bottle averages. All three ranges should still be centred on 505 ml.
---

# 69 A 90% range for fuel economy

## “Within what interval will the sample mean fall with 90% probability?”

**Sample 4(b) · Revision 02:03:54–02:08:23**

Fuel economy has mean 27 mpg and standard deviation 1.25 mpg. The driver records 16 fill-ups.

| Step | What to ask | Result |
|---|---|---|
| 1 | How much do means of 16 vary? | $1.25/\sqrt{16}=0.3125$ mpg |
| 2 | Which F2 row has **middle area** 0.90? | $z=1.645$ |
| 3 | How far either side of 27? | $1.645(0.3125)=0.51406\ldots$ mpg |
| 4 | Subtract and add that distance | **26.49 to 27.51 mpg** |

> [!tip] What is moving?
> Here the population mean **27** is given. The means of different samples move around it. On page 72 you have a sample mean and ask which population targets are compatible with it. The centre of the interval changes.

## How do I know which interval I am finding?

**Stats 3.3, 00:13:15–00:15:40; Stats 4.2, 00:10:36–00:11:14.** Look at the number that the question **already knows**.

| Question | Centre of the calculation | What the ends describe |
|---|---|---|
| The population mean is 27 mpg. Where will a sample mean fall? | Known population mean 27 | Likely sample averages |
| The paper sample averaged 216.007 mm. Which population means are compatible with it? | Observed sample mean 216.007 | A confidence interval for the population mean |

**Why use 1.645 instead of 1.282?** Revision 02:05:41–02:07:50. In the fuel question 10% lies outside the interval. There is **5% on each side**. The 90th percentile leaves the entire 10% above a single score. See page 65.

## Show the unrounded endpoints

**Stats 3.3, 00:09:04–00:11:07.** On paper keep the parts separate: centre, cut-off, standard error. The last two multiply to give a distance. Only then subtract and add.

```text
Centre                 27
Distance                1.645 × (1.25 ÷ √16) = 0.5140625
Lower end              27 − 0.5140625        = 26.4859375
Upper end              27 + 0.5140625        = 27.5140625
```

Round the endpoints at the end. If the question asks about **one** reading, use the original standard deviation. For the **average** of 16 readings, use the standard error above.

> [!question] What is the 0.5140625 in this calculation?
> It is the distance from 27 to one end in mpg. It is neither the entire width nor a probability.
---

# 70 Bias, precision and sample size

**Stats 3.3 · 00:05:30–00:08:53 · Practice 30, Q8–10**

Suppose two rules for estimating a quantity both give the right answer **on average**. One gives widely scattered answers. The other tends to stay close. Which would you prefer?

The practice question calls the widely spread rule A and the other rule B. Picture the results after taking many samples of the same size. Each dot stands for an estimate. The vertical mark is the true value.

```text
A      •      •       •    │    •       •      •
B                    • • • │ • • •
                           ↑
                       true value
```

**Interpretation of the practice question:** both groups are centred correctly, so both rules are **unbiased**. B has less spread. Of these two unbiased rules, B is more **efficient**. The dots illustrate the comparison, not measured data.

## Three words, three different questions

| Word | What are you comparing? | What you want to see |
|---|---|---|
| Unbiased | Average estimate across many samples versus the true value | Correct centre |
| Efficient | Two unbiased rules at the same sample size | Smaller spread |
| Consistent | The same rule as sample size grows | Estimates concentrate near the true value |

An unbiased rule can miss on a particular sample. The definition is about the centre over repeated samples, not a promise about one result.

## What if the original population is skewed?

**Stats 3.3, 00:11:07–00:12:51 · Practice 30, Q10.** The practice question uses samples of 40. Why use a normal curve when the original observations are strongly skewed?

The **central limit theorem** is about the distribution of the **means**. For independent observations from the same population with finite mean and standard deviation, that distribution tends towards a normal shape as sample size grows.

**What to write:** a normal approximation for the sample mean may be reasonable at 40. The recording uses 30 as a rule of thumb, not a guarantee. The original measurements can remain skewed. For an already normal population, the lecture uses a normal model for averages even with smaller samples.

> [!question] Does taking a bigger sample make every individual value look more normal?
> No. It is the distribution of repeated sample means that becomes approximately normal.
---

# 71 Hypotheses, tails, errors and power

**Stats 4.1 · 00:00:01–00:08:24, 00:13:51–00:18:53 · F2**

What would count as a problem? If the worry is **underfilling**, only a low mean supports it. If the machine must hit a target, either direction can matter. Choose the direction and the risk of a false alarm **before** looking at the sample result.

The **null hypothesis** $H_0$ is the starting claim. The **alternative** $H_1$ says what would count as evidence against it. Write both about the population mean $\mu$, not the sample mean. Use the target $\mu_0$ at the boundary for the calculation.

| Wording | Null | Alternative | Rejection region at 5% |
|---|---|---|---|
| Below target | $\mu\ge\mu_0$ | $\mu<\mu_0$ | $z<-1.645$ |
| Different from target | $\mu=\mu_0$ | $\mu\ne\mu_0$ | $z<-1.96$ or $z>1.96$ |
| Above target | $\mu\le\mu_0$ | $\mu>\mu_0$ | $z>1.645$ |

![[afods-tails.svg|560]]

**Stats 4.1, 00:18:53; Stats 4.2, 00:03:18.** Read the significance row and the correct tail column in the second small F2 table. In the two-tailed 5% test, each end gets 2.5%. The total is still 5%.

## Explain both errors in the story’s words

**Stats 4.1 · 00:09:31–00:13:51 · Underfilling question**

| Reality | Reject the null: report underfilling | Fail to reject: no alarm |
|---|---|---|
| Mean meets the minimum | **Type I**: false alarm. You may stop a working line. | Correct |
| Mean is too low | Correct | **Type II**: miss the fault. Underfilled goods may go out. |

$\alpha$ is the chosen false-alarm level. For the one-sided test use the boundary $\mu=\mu_0$ to set the cut-off. $\beta$ is the chance of a Type II error at the alternative considered. **Power** is $1-\beta$, the chance of detecting that departure. At fixed sample size, making false alarms rarer can increase missed faults. Compare the actual consequences if asked which costs more.

**Sample 4(c) · Revision 02:09:11–02:10:13.** For the 1,000 tests in this question the nulls are true and the stated Type I error rate is $\alpha=0.05$. Expect $1000(0.05)=50$ false alarms. That is an expectation, not a promise of exactly 50.

> [!question] Does a two-tailed 5% test put 5% at both ends?
> No. Each end has 2.5%.
---

# 72 Test a mean, p-values and intervals

**Stats 4.2 · 00:00:04–00:06:19 · F2, Test Statistics**

The paper cutter should cut sheets 216 mm wide. The **known population** standard deviation is 0.023 mm. A random sample of 50 averages 216.007 mm. Is the mean width **above** target at the 5% level?

## Critical-value method

| Step | Working |
|---|---|
| Claim | $H_0:\mu\le216$, $H_1:\mu>216$. Right tail. |
| Decision rule | At $\alpha=0.05$, reject for $z>1.645$ (F2). |
| Gap | $216.007-216=0.007$ mm |
| Standard error | $0.023/\sqrt{50}=0.00325269\ldots$ mm |
| How many standard errors? | $z=0.007/(0.023/\sqrt{50})\approx2.152$ |
| Decision | $2.152>1.645$. Reject $H_0$. There is evidence the machine cuts too wide on average. |

A small physical gap can still be large compared with the variation in sample means. Keep the unrounded standard error in your calculator.

## If the question says “different” instead

**Stats 4.2 · 00:06:19–00:07:53**

Now $H_0:\mu=216$ and $H_1:\mu\ne216$. The z-score stays 2.152. The cut-offs move to −1.96 and 1.96. Reject: there is evidence that mean width differs from 216 mm.

**Use the route the question names.** These are alternatives for that two-tailed question, not extra steps to do every time.

- **p-value** (00:08:12–00:10:29). Under the null, how often would a result be at least this far out in either direction? Two tails: double the upper-tail area here. In a one-tailed test use only the specified tail. The recording gives about 0.031, below 0.05. Reject. F2 does not tabulate that exact area.
- **95% confidence interval** (00:10:36–00:11:14). Centre it on the **sample mean**: $216.007\pm1.96(0.023/\sqrt{50})$. This gives about 216.0006 to 216.0134 mm. The target 216 is outside. Rounding to two decimals too early hides that difference.

> [!warning] “How many samples are needed to reject?” · 2025 and 2026 questions
> Here $n$ is missing. F2 gives the test statistic for a **known** sample size. The available recordings do not work through solving this question for $n$. Do not mistake the “four times as many” rule on page 67 for a solution to this question.

**Stats 4.1, 00:08:24.** When a result is inside the cut-offs, write “fail to reject” and say what the data did not establish. You have not proved the null.

> [!question] Is a p-value the probability that the null is true?
> No. It describes results at least as extreme assuming the null.
---

# 73 What changes the test decision?

**Stats 4.1, 00:15:21–00:19:58; Stats 4.2, 00:04:27–00:07:53 · Practice 32, Q2–5**

A filling machine should average 500 ml. The population standard deviation is 2 ml. You sample 25 bottles. The first sample averages 500.9 ml.

## Fix the rule before looking at the result

If the concern is overfilling, $H_0:\mu\le500$ and $H_1:\mu>500$. Use the right tail. At 5% the cut-off is **1.645**. If a departure in either direction matters, $H_0:\mu=500$, $H_1:\mu\ne500$ and the cut-offs are **−1.96 and 1.96**.

## Same machine, two different sample means

The standard error is $2/\sqrt{25}=2/5=0.4$ ml. Only the observed mean changes.

| Step | Sample A | Sample B |
|---|---|---|
| Sample mean | 500.9 ml | 500.5 ml |
| Gap above 500 | 0.9 ml | 0.5 ml |
| Gap divided by standard error | $0.9/0.4=2.25$ | $0.5/0.4=1.25$ |
| Right-tailed decision | $2.25>1.645$ | $1.25<1.645$ |
| What to write | Reject. There is evidence of overfilling. | Fail to reject. Not enough evidence of overfilling. |

**If the worry is either direction**, compare A with the two-tailed limits. Since $2.25>1.96$, reject. The conclusion now says “the mean differs from 500 ml”. The calculation did not change, but the question did.

## Same evidence, stricter threshold

**Stats 4.2, 00:08:12–00:10:29 · Practice 32, Q11–12.** Back in the paper-width example the question gives a two-tailed p-value of 0.0314.

| Chosen level | Compare | Decision |
|---|---|---|
| 5% | $0.0314<0.05$ | Reject |
| 1% | $0.0314>0.01$ | Fail to reject |

> [!question] Does the second decision prove the machine is on target?
> No. It says the evidence did not pass the stricter threshold. The observed sample did not change.
---

# 74 Correlation and the t-test

**Stats 1.2 · 00:24:15; Stats 1.3 · 00:32:00–00:35:08; Stats 4.3 · 00:00:02–00:03:57 · F1**

Trace the points from left to right. Falling gives a negative sign. Rising gives a positive sign. The tighter the points sit around a **straight** line, the closer the magnitude is to 1. Steepness alone does not tell you the strength.

![[afods-scatter.svg|560]]

For **increasing r**, put the strongest downward pattern first, then weaker downward, near zero, weak upward, strong upward. Near zero means little **linear** association. A curve can still be clear.

## Compute r from pairs

**Practice 21, Q11 · Stats 4.3, 00:02:17**

The pairs are $(1,1),(2,3),(3,2),(4,4)$. Both means are 2.5. Subtract each column’s own mean to get $d_x$ and $d_y$. Keep the pairs together.

| x | y | $d_x$ | $d_y$ | Product | $d_x^2$ | $d_y^2$ |
|---|---|---|---|---|---|---|
| 1 | 1 | −1.5 | −1.5 | 2.25 | 2.25 | 2.25 |
| 2 | 3 | −0.5 | 0.5 | −0.25 | 0.25 | 0.25 |
| 3 | 2 | 0.5 | −0.5 | −0.25 | 0.25 | 0.25 |
| 4 | 4 | 1.5 | 1.5 | 2.25 | 2.25 | 2.25 |
| Sum | | | | **4** | **5** | **5** |

The product total is $SS_{xy}$. For **sample covariance**, divide by $n-1$: $4/3$. For **correlation**, use the two square totals instead: $r=4/\sqrt{5(5)}=0.8$. The association is positive.

## Is the population correlation different from zero?

**Stats 4.3 · 00:04:08–00:09:20 · GMAT scores · F2, Regression**

1. $H_0:\rho=0$, $H_1:\rho\ne0$. Two tails, 5%. The sample has $n=30$, $r=0.4356$.
2. Degrees of freedom $=30-2=28$. The lecturer’s t-table gives cut-offs $\pm2.048$ for this case.
3. $t=0.4356\sqrt{28/(1-0.4356^2)}\approx2.561$. This exceeds 2.048. Reject: there is evidence of a linear association between the scores.

**F2 gives the t formula, not a t-table.** The bottom diagrams are for z. Do not use 1.96 here. The required t cut-off depends on the degrees of freedom.

> [!question] Is a statistically significant correlation necessarily strong?
> No. A large sample can detect a small association.
---

# 75 Fit and interpret a regression line

**Stats 4.3 · 00:10:26–00:15:15 · F2, Regression**

A fitted line predicts y from x. In $\hat y=b_0+b_1x$, the hat means **predicted**. The intercept $b_0$ is the prediction at zero. The slope $b_1$ is the change in predicted y for **one extra unit of x**.

![[afods-line.svg|385]]

**Sample 4(d) · Revision 02:11:11–02:14:36.** The processor model gives watts as $15.73+0.032x$ for speed x in MHz. Each extra MHz adds 0.032 watts to the prediction. At 3000 MHz, $15.73+0.032(3000)=111.73$ watts. The intercept is 15.73 watts at 0 MHz. Zero MHz does not describe a working processor. The question gives no observed range.

For two price lines, the higher **slope** means a higher charge per unit. To compare the actual bills, put the **same requested usage** into each line. A higher starting charge can change which is cheaper. A prediction far outside the observed range is extrapolation.

## Fit the line from data

**Stats 4.3 · 00:16:15–00:23:15 · Practice 33, Q5**

For $x=1,2,3,4,5$ and $y=2,4,5,4,5$, the means are 3 and 4. Subtract these new means, as on page 74. The lecturer explains the formulas; the arithmetic below uses the practice question.

| x | y | $x-3$ | $y-4$ | Product | Squared x gap |
|---|---|---|---|---|---|
| 1 | 2 | −2 | −2 | 4 | 4 |
| 2 | 4 | −1 | 0 | 0 | 1 |
| 3 | 5 | 0 | 1 | 0 | 0 |
| 4 | 4 | 1 | 0 | 0 | 1 |
| 5 | 5 | 2 | 1 | 2 | 4 |
| Sum | | | | **6** | **10** |

Slope $b_1=SS_{xy}/SS_{xx}=6/10=0.6$. Intercept $b_0=4-0.6(3)=2.2$. The fitted line is **$\hat y=2.2+0.6x$**. At $x=6$ it gives 5.8, just outside the observed x range.

**Check only · Practice 33, Q12.** At the mean input, $x=3$, the fitted value is $2.2+0.6(3)=4$, the mean y. For the residuals and $R^2$, keep these five pairs and go to 76.

> [!question] Who charges more per mile?
> The company with the larger slope, not necessarily the higher starting fee.
---

# 76 Residuals and explained variation

**Stats 4.3, 00:19:44–00:22:42 and 00:24:57–00:29:49 · Practice 33, Q5 and Q9**

Page 75 gives the fitted line $\hat y=2.2+0.6x$. The mean of the observed y values is 4. How do you get the totals **2.4** and **6** if the question gives only the pairs?

## Work across one row first

For $x=1$ the observed value is 2. The line predicts $2.2+0.6(1)=2.8$. The residual is **observed minus predicted**, $2-2.8=-0.8$. Squaring it gives 0.64. Compare the same observation with the mean: $(2-4)^2=4$.

| x | y | Predicted | Residual | Residual squared | $(y-4)^2$ |
|---|---|---|---|---|---|
| 1 | 2 | 2.8 | −0.8 | 0.64 | 4 |
| 2 | 4 | 3.4 | 0.6 | 0.36 | 0 |
| 3 | 5 | 4.0 | 1.0 | 1.00 | 1 |
| 4 | 4 | 4.6 | −0.6 | 0.36 | 0 |
| 5 | 5 | 5.2 | −0.2 | 0.04 | 1 |
| Sum | | | | **SSE = 2.40** | **SST = 6** |

$$R^2=1-\frac{2.4}{6}=0.60$$

**Answer:** the fitted line explains 60% of the observed variation in y. If you only have a picture, the closer the points lie to the line, the better the fit looks. I found no worked procedure in the recordings for getting an exact numerical $R^2$ from a sketch alone.

## Three answers that need different evidence

**Stats 4.3, 00:09:40, 00:13:50; Revision 02:13:37–02:14:36**

- **How strong?** Use the magnitude of r. **Significant?** Use the test on page 74. With enough data even a small correlation can be significant.
- **Does one variable cause the other?** A fitted prediction alone does not establish cause (Stats 4.3, 00:13:50).
- **From a graph?** Read the y-value at zero for the intercept if visible. The slope describes the change in y for a unit increase in x (Stats 4.3, 00:10:26–00:11:29). An intercept can be mathematically clear but unrealistic in context.

> [!warning] Questions still missing a recorded method
> Minimum-gate circuits, IEEE relative error and solving a rejection question for sample size. The January checklist identifies the sample-size item but does not supply a worked solution.

> [!question] Does 60% explained mean 60% correct predictions?
> No. It refers to the share of variation in y explained by the line.
