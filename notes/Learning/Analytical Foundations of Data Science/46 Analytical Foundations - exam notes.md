---
topic: "Analytical Foundations of Data Science | Exam notes"
lecture: "BUCI091H7 recordings 1.1–5, statistics 1.1–4.3 and Revision Session EVENING; local practice questions"
aliases: [AFoDS consolidated exam notes]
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

- [[#09 Binary arithmetic and place values]]

- [[#10 Signed numbers, overflow and fractions]]

- [[#11 Divide, double, borrow and subtract]]

- [[#12 IEEE 754 encoding, decoding and rounding]]

## Vectors and matrix products

- [[#13 Vectors, length and distance]]

- [[#14 Rank points by distance or angle]]

- [[#15 Addition, scaling, transpose and Ax]]

- [[#16 Matrix products by hand]]

- [[#17 Compare AB with BA]]

- [[#18 Mixed products and column multiplication]]

## Equations and inverses

- [[#19 Elimination and back substitution]]

- [[#20 Solve a three-equation system]]

- [[#21 Gauss–Jordan and free variables]]

- [[#22 Find an inverse]]

## Eigenvectors and powers

- [[#23 Eigenvalue or eigenvector]]

- [[#24 Row reduction for 4 and −4]]

- [[#25 Build P and D]]

- [[#26 Compute P inverse by hand]]

- [[#27 Matrix powers and rebuilding A]]

## Decompositions

- [[#28 Singular values and SVD]]

- [[#29 Singular vectors and compact SVD]]

- [[#30 Rebuild M and measure the error]]

- [[#31 Spectral form, compression and PCA]]

## Describing data

- [[#32 Data types and measurement levels]]

- [[#33 Graphs and frequency tables]]

- [[#34 Stem and leaf, graphs and scales]]

- [[#35 Price bands, counts and bin widths]]

- [[#36 Means, median, mode and growth]]

- [[#37 Spread, variance and z-scores]]

- [[#38 Quartiles, box plots and skew]]

## Probability

- [[#39 Probability rules and odds]]

- [[#40 Contingency tables and trees]]

- [[#41 Complete a table from counts]]

- [[#42 Complete a table from a given probability]]

- [[#43 Bayes and counting]]

- [[#44 Fraud alerts: reverse a probability]]

## Distributions and sampling

- [[#45 Discrete probability, CDF and mean]]

- [[#46 Binomial probabilities and counts]]

- [[#47 At least, more than and middle areas]]

- [[#48 Uniform and normal distributions]]

- [[#49 Read z-tables and recover a score]]

- [[#50 Sampling and standard error]]

## Tests and regression

- [[#51 Hypotheses, tails, errors and power]]

- [[#52 Test a mean, p-values and intervals]]

- [[#53 What changes the test decision?]]

- [[#54 Correlation and the t-test]]

- [[#55 Fit and interpret a regression line]]

- [[#56 Residuals and explained variation]]
---

# 02 What is the question asking?

A single word can change the calculation. Find the wording on the left, then check the choice beside it. Page 1 lists the topics.

| If the question says… | Decide this first | Page |
|---|---|---|
| “Is it in DNF?” | Judge it as written. For “convert”, replace arrows and XOR first. | 04–05 |
| “All satisfying assignments” | Read the true rows. For full DNF write a group for each one. | 06–08 |
| “Interpret these bits” | Unsigned, signed or floating point? The same bits can mean different numbers. | 09–12 |
| “Nearest” or “smallest angle” | Length of the difference, or angle between directions? | 14 |
| “Solve” or “find the inverse” | Put the constants or a whole identity matrix on the right. | 19–22 |
| “All eigenvectors” | Keep the free multiplier. One vector is only an example. | 23–24 |
| “Decompose” | Check the requested form before building the matrices. | 25, 28–31 |
| “Average price” | Exact values or bands? Decide what the data support. | 35–36 |
| “Given”, “among”, “of those” | Use 41 for missing counts, 42 for a given probability, 43–44 for reverse questions. | 40–44 |
| “At least” or “more than” | Does the number on the boundary count? | 47 |
| “Middle 90%” | One reading or a mean? How much is left in each tail? | 47–50 |
| “Evidence for a change” | One direction or both? Write the conclusion in context. | 51–53 |
| “Interpret the fit” | Strength, slope or explained variation? | 54–56 |

## What to bring

**F1 and F2** refer to pages 1 and 2 of *Commonly Used Formulas*. Bring both pages (Revision 01:27:01). The sheet has selected normal cut-offs, not a full z-table or t-table.

**Sources.** LA means linear algebra. Logic is 4.1–4.2. Numbers means Lecture 5. Stats includes the recordings named Sec. Revision means the evening session. Practice numbers identify the numbered note and question. Paper references use the questions and extracts available in the course folder.

> [!warning] Where the recordings stop
> I found no worked procedure for minimum-gate circuits or IEEE relative error (2024), or for choosing a sample size to reject a null hypothesis (2025 and 2026). The related pages explain the recorded methods only.

**For revision:** cover the answer at the foot of a topic page. Say what you would do or why, then uncover the answer. In the exam, use it to check the step.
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

**Full DNF from a truth table** (Logic 4.2, 00:31:56). Take only the true rows. In each row write a letter for 1 and its negation for 0. Join the letters with AND. Join the rows with OR. The single true row in page 06 gives $X\land Y\land\neg Z$. Every variable appears.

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

# 09 Binary arithmetic and place values

**Numbers Part 1 · 00:02:26, 00:07:21–00:18:03**

A bit is one switch, 0 or 1. A word is a group of bits. A 1 means “take this column’s value”. The column just left of the point is worth **one**, because $2^0=1$. Each step left doubles the value. Each step right halves it.

**2025 question · Numbers Part 2, 00:13:46** · Read $1001.1001_2$.

| Place | 8 | 4 | 2 | 1 | Point | 1/2 | 1/4 | 1/8 | 1/16 |
|---|---|---|---|---|---|---|---|---|---|
| Bit | 1 | 0 | 0 | 1 | . | 1 | 0 | 0 | 1 |
| Take | 8 | 0 | 0 | 1 | . | 0.5 | 0 | 0 | 0.0625 |

**Answer:** $8+1+0.5+0.0625=9.5625$. The little 2 says which base to use. It does not multiply the answer.

**Going back to binary** (Numbers Part 1, 00:12:00–00:18:03; Practice 15, Q2). For 22, the largest place that fits is 16. That leaves 6. Skip 8, take 4, take 2, skip 1. In place order, `10110`. For the divide-by-two layout see 11. With $n$ unsigned bits you have $2^n$ patterns, starting at zero. Four bits can hold 0 to 15.

## Carry or borrow?

**Numbers Part 1 · 00:18:09 and 00:20:49**

```text
      0011     3             1000     8
    + 0101     5           − 0101     5
    ------                 ------
      1000     8             0011     3
```

**Add from the right.** If the column totals 2, write 0 and carry 1. If it totals 3, write 1 and carry 1. In the first sum, the carry moves through both middle columns.

**Subtract from the right.** If the top bit is too small, borrow. The neighbour gives up **one** of its units. You get **two** of yours. If the neighbour is zero, keep going left until you find a 1.

**2026 question:** subtract `0011` from `1101` as positive four-bit numbers.

```text
Place                  8  4  2  1
Top                    1  1  0  1
After lending one 4    1  0  2  1    (working values, not bits)
Subtract               0  0  1  1
                       ----------
Answer                 1  0  1  0
```

The ones cancel. In the twos column, $2-1=1$. The fours column has already paid for that borrow. **Answer: `1010`**. The question said positive, so the leading 1 is worth 8.

> [!question] What is left in the fours column after it lends one four?
> Zero in this example. Do not spend the same four twice.
---

# 10 Signed numbers, overflow and fractions

**Numbers Part 2 · 00:00:16–00:10:22 · Practice 16, Q1**

What does `1110` mean? You need the **encoding** first. Unsigned, it is $8+4+2=14$. In four-bit two’s complement it means $-2$.

| Representation | How negatives work | Zero in four bits |
|---|---|---|
| Sign and magnitude | First bit gives the sign; read the rest as size | `0000` and `1000` |
| Ones’ complement | Flip every bit | `0000` and `1111` |
| Two’s complement | Flip every bit and add 1, keeping the width | `0000` only |

For **two’s complement**, a leading 0 means read normally. With a leading 1, recover the size first, then put the minus sign back.

```text
                            Practice 16 Q1    Sample 1(c), end of word
Given                           1110             111…1101
Flip                            0001             000…0010
Add one                       + 0001           + 000…0001
Size                            0010             000…0011
Signed answer                     −2                   −3
```

## Did the sum overflow?

**Numbers Part 2 · 00:10:54–00:13:38**

Four-bit two’s complement holds $-8$ to $+7$. In `0101 + 0100 = 1001`, the sum should be $5+4=9$. The stored bits say $-7$. **Overflow**, even though nothing carried out. For signed addition, two positives cannot give a negative, and two negatives cannot give a non-negative.

Practice 16, Q5: `0010 + 1110 = 1 0000`. Keep the last four bits. $2+(-2)=0$ fits. That carry did **not** mean signed overflow.

## How do I write 0.375 in binary?

**Numbers Part 2 · 00:16:09 · Practice 16, Q8**

Double the fraction. Write down the whole part. Only the fraction goes into the next row.

| Double | Write | Carry on with |
|---|---|---|
| $0.375\times2=0.75$ | 0 | 0.75 |
| $0.75\times2=1.5$ | 1 | 0.5 |
| $0.5\times2=1$ | 1 | 0, stop |

Read **top to bottom**: $0.011_2$. The 1s are worth a quarter and an eighth.

> [!question] Does a carry out prove signed overflow?
> No. In two’s complement, 2 plus −2 fits.
---

# 11 Divide, double, borrow and subtract

**Numbers Part 1, 00:13:52; Part 2, 00:16:09 and 00:17:43**

## Convert 6.375 to binary

**Practice 16, Q9.** Split at the point. For 6, keep the remainder and divide the quotient again. For 0.375, keep the whole bit and double the remaining fraction.

| Whole part: divide | Remainder | Fractional part: double | Whole bit |
|---|---|---|---|
| $6=2(3)+0$ | 0 | $0.375(2)=0.75$ | 0 |
| $3=2(1)+1$ | 1 | $0.75(2)=1.5$ | 1 |
| $1=2(0)+1$ | 1 | $0.5(2)=1$ | 1 |
| Read **up** | **110** | Read **down** | **011** |

**Answer: $110.011_2$.** The first whole-number remainder belongs in the ones place next to the point. The first fractional bit goes just to the right of the point.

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

The temporary 2s are working marks. Each column that passes the borrow along receives two units, lends one and keeps one.

## Signed subtraction by addition

**Numbers Part 2, 00:05:55 and 00:10:03 · Practice 16, Q4**

For $6-3$ in four-bit two’s complement, change **3** into −3. Flip 0011 to 1100 and add one to get 1101. Then add 0110 and 1101. You get 1 0011. Keep the four low bits: **0011, or 3**.

**IEEE 754 · Part 3, 00:02:45, 00:04:08 and 00:12:41.** To normalise, moving the point left gives a positive exponent; moving it right gives a negative one. Store $e+127$ and decode by subtracting 127. In the sample’s $1/7$ example the discarded part is more than halfway to the next value, so the nearest choice is up. The lecture mentions other rounding modes too. I found no worked relative-error calculation in the recordings.

> [!question] Which bits do I read from the bottom up?
> The whole-number remainders. Fractional bits run downwards.
---

# 12 IEEE 754 encoding, decoding and rounding

**Numbers Part 3 · 00:02:45–00:04:55** · Single precision uses 32 bits. For an ordinary number move the point until one 1 sits to its left. Moving left gives a positive exponent, right a negative one. The number of places gives its size.

![[afods-ieee.svg|540]]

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

**Decode in reverse** (Part 3, 00:04:55–00:05:49). `1 | 10000001 | 010…0` has negative sign. The stored exponent is 129, so $e=129-127=2$. Put the leading 1 back: $1.01_2\times2^2=101_2=5$. Answer **−5**.

## What if the fraction keeps repeating?

**Sample 1(d) · Revision 01:33:17–01:34:08, 01:39:16; Numbers Part 3, 00:04:08, 00:11:34**

Double $1/7$ to get $2/7$, then $4/7$, then $8/7$. Write 0, 0, 1. The remainder is $1/7$ again. So $0.001001\ldots_2=1.001001\ldots_2\times2^{-3}$. The first 23 stored fraction bits end in `100`. The discarded part starts `1001…`, so **round to nearest** rounds up here. Other modes exist (Part 3, 00:12:41).

```text
0 | 01111100 | 00100100100100100100101
```

> [!warning] The recordings disagree
> Revision 01:36:18 uses 128. Part 3, 00:04:08, and the 2026 question hint say **127**. The word above uses $127-3=124$. Do not store the leading 1 twice. The recordings do not work through the 2024 relative-error calculation.

**Special fields** (Part 3, 00:07:49–00:11:34). Exponent all zeros: zero if the fraction is zero, otherwise a subnormal with no hidden 1. All ones: infinity if the fraction is zero, otherwise NaN. **Cancellation** (00:14:06): subtract nearly equal rounded values and the small difference can be dominated by the rounding errors.

> [!question] Do I store the first 1 of an ordinary normalised number?
> No. Store the bits after the point.
---

# 13 Vectors, length and distance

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

# 14 Rank points by distance or angle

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

# 15 Addition, scaling, transpose and Ax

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

# 16 Matrix products by hand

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

# 17 Compare AB with BA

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

# 18 Mixed products and column multiplication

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

The input $(4,2)$ means take four copies of column 1 and two copies of column 2. The result is the same as the row method on page 15.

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

# 19 Elimination and back substitution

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

In two variables, intersecting lines have one common point, separate parallel lines have none, and coincident lines have infinitely many. If the question names Gauss–Jordan, use page 21 instead of stopping at a staircase.

**Check only:** put the labelled values back into the original rows. For the staircase, $24-2(14)+3=-1$, $14-3(3)=5$, and $x_3=3$. For unequal coefficients, see the next page.

> [!question] Which equation starts back substitution?
> The bottom one, where the last unknown is already alone.
---

# 20 Solve a three-equation system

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

# 21 Gauss–Jordan and free variables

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

# 22 Find an inverse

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

# 23 Eigenvalue or eigenvector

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

# 24 Row reduction for 4 and −4

**Practice paper, eigenvectors Task 2(a) · LA 2.3, 00:09:32; LA 2.2, 00:10:48–00:17:34**

Use the same A as page 23. Each time **start from A again**, not from the reduced rows for the last eigenvalue. The right side stays zero. These are whole-row instructions; each one uses the latest rows.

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

# 25 Build P and D

**LA 3.2 · 00:07:32–00:09:26 · Practice paper, eigenvectors Task 2(b)**

An eigendecomposition writes $A=PDP^{-1}$. Every column of P needs a partner in the **same position** on the diagonal of D. P must be invertible.

**LA 2.3, 00:09:32** · Repeat the reduction on page 23 for each supplied value. Here are the two non-zero reduced equations in each case. Choose a non-zero last entry to give whole numbers.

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
| An explanation of how to find the inverse | You have described the whole-row procedure on page 22. |
| The actual inverse, with working | Use the six-column layout on page 26. |
| A power or the original A | Use page 27. |

**Check the pairing, not the appearance.** The first column is $(-2,-1,2)$. Page 23 gives its output $(-4,-2,4)$. The multiplier is **2**, so the first diagonal entry must be 2. Changing the order of columns means changing the order of their partners too.

**Sample 2(b) · Revision 00:27:06–00:32:28.** When the supplied eigenvalues in column order are −3, 3, 1, D alone is:

```text
 [ −3   0   0 ]
 [  0   3   0 ]
 [  0   0   1 ]
```

> [!question] If I swap columns of P, what else moves?
> The matching diagonal entries of D.
---

# 26 Compute P inverse by hand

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

# 27 Matrix powers and rebuilding A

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

Move that answer to the left. Put the inverse from page 26 above the gap.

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

# 28 Singular values and SVD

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

# 29 Singular vectors and compact SVD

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

# 30 Rebuild M and measure the error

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

# 31 Spectral form, compression and PCA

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

Compare −20 with −2. One mismatch is enough: this A is not symmetric. It has the eigendecomposition on page 25, but not a real orthogonal spectral decomposition.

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

**Different instruction:** if the paper tells you to set the **second** value to zero, do exactly that. Page 30 removes the second term, even though it is larger. The question chose the term for you.

> [!question] What is the quickest symmetry check in this example?
> Compare −20 with −2 across the diagonal. They differ.
---

# 32 Data types and measurement levels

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

**Stats 1.1, 00:15:49.** Fahrenheit temperatures have meaningful differences but no true zero. A book’s weight does have a true zero. For ordered bands use 35. For exact observations use 36.

> [!question] Are three stars three times as good as one?
> No. A ranking alone does not justify ratios.
---

# 33 Graphs and frequency tables

**Stats 1.2 · 00:01:37–00:06:45**

The lecture has 44 price-to-earnings ratios. Does the reader need to recover the original numbers, see clusters, or see a trend? That decides the graph.

| What do you need to see? | What to draw |
|---|---|
| Individual values in order | **Stem and leaf**. For 7 and 9 write `0 : 7 9`. Key: `1 : 3` means 13. Repeat leaves for repeats. |
| Ties in a short list | **Dot plot**. Four occurrences of 10 make four dots stacked over 10. |
| Shape of a numerical distribution | **Histogram**. Use adjoining intervals, with no double counting at a boundary. |

## Build the histogram from counts

**Stats 1.2 · 00:06:45–00:15:00 · The 44 ratios**

If no intervals are supplied, choose them first (page 35). Put 10 in the **second** group, not both. The groups have equal width. Divide a count by 44 for its relative frequency. Keep a running total for “how many below…?”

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

# 34 Stem and leaf, graphs and scales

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

# 35 Price bands, counts and bin widths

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

# 36 Means, median, mode and growth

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
- **Exact repeated values:** use value times frequency, then divide by the total count. The worked table decision is on page 35.
- **Midrange** uses the extremes: $(\min+\max)/2$. A **trimmed mean** removes the specified share from each end before averaging. The recording rounds the number removed down to a whole observation (00:10:54).

> [!question] Are the two middle values always observations 4 and 5?
> Only for a sorted list of eight. Count observations, not table rows.
---

# 37 Spread, variance and z-scores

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

# 38 Quartiles, box plots and skew

**Stats 1.3 · 00:25:00–00:28:20 · F1, IQR and Midhinge**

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

# 39 Probability rules and odds

**Stats 2.1 · 00:00:30–00:07:14, 00:07:29–00:16:53 · F1, Probability**

Roll a die. The **experiment** is one roll, the **sample space** is the list of possible outcomes $\{1,2,3,4,5,6\}$, and an **event** is a set of outcomes. The chance of an impossible event is 0. The whole space has probability 1.

| Where does the probability come from? | Approach |
|---|---|
| Observed share across repeated trials | Empirical. Over many trials the relative frequency settles towards the probability (law of large numbers). |
| Counting equally likely outcomes | Classical. Divide favourable outcomes by total outcomes. |
| An informed judgement | Subjective. Say whose judgement it is. |

**Practice 23, Q12 · Stats 2.1, 00:06:25–00:07:58.** In 60 rolls, 14 sixes give an observed share of $14/60\approx0.233$. For a fair die, the classical chance is $1/6$. To convert counts to shares, divide each count by the same total.

## “A queen or a red card”

**Stats 2.2 · 00:00:41–00:06:47**

| One draw | Red | Black | Total |
|---|---|---|---|
| Queen | 2 | 2 | 4 |
| Not a queen | 24 | 24 | 48 |
| Total | 26 | 26 | 52 |

**OR** means the union. Count the 4 queens and 26 red cards. Both lists include the two red queens. Subtract them once: $(4+26-2)/52=28/52$. **AND** means just the overlap, $2/52$. **Neither** is the complement of the union: $1-28/52=24/52$.

## Can both happen? Does knowing one change the other?

**Stats 2.2 · 00:05:36, 00:06:52, 00:07:59, 00:13:12, 00:17:14**

- **Mutually exclusive:** cannot happen together. The overlap is zero. **Collectively exhaustive:** together they cover every possibility. Red and black in this pack meet both conditions.
- **Independent:** learning B leaves the chance of A unchanged. In the table $P(\text{queen}\mid\text{red})=2/26=4/52$. A queen and red can coincide, yet they are independent.
- For **AND** in general, multiply $P(B)$ by $P(A\mid B)$. Only replace the second factor with $P(A)$ when independence is justified.

**Odds** (00:15:29). Four to one **against** means four losing parts to one winning part. Chance of winning: $1/(4+1)=0.2$. Going back, odds for are $0.2/0.8=1/4$; odds against are $0.8/0.2=4/1$.

**Backup systems** (00:20:09). With independent failure chances of 0.03, both computers fail with probability $0.03^2=0.0009$. A shared cause of failure would call independence into question.

> [!question] Can a red card also be a queen?
> Yes. Subtract the two red queens once when counting the union.
---

# 40 Contingency tables and trees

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
| Executive **and** high (joint) | All graduates | $15/360=4.17\%$ |
| High **given executive** | Only the executive row | $15/37=40.54\%$ |
| Executive **given high** | Only the high column | $15/27=55.56\%$ |

## What if a count is missing?

**Stats 2.3 · 00:02:32 and 00:05:58; Stats 2.2 · 00:13:12 · Totals only: 41 · Conditional input: 42**

The executive row has 37 people. If the high count is hidden, the other cells leave $37-6-16=15$. A conditional share applies to the **condition’s total**. Page 42 uses the MBA table to work backwards from a conditional share.

Two blanks and one total? You only know their sum. Check the crossing column or a given conditional probability before assigning either value.

## When the second choice depends on the first

**Stats 2.3 · 00:07:23–00:11:20 · 44 funds**

```text
                       Low 11/21     → 11/44
           Bond 21/44 ─Medium 7/21   →  7/44
          /            High 3/21     →  3/44
 44 funds
          \            Low 3/23      →  3/44
           Stock 23/44─Medium 9/23   →  9/44
                       High 11/23    → 11/44
```

**Multiply along one path.** The chance of a bond fund with low costs is $(21/44)(11/21)=11/44$. For low costs by either route add the two disjoint paths: $11/44+3/44=14/44$. Notice how the denominator changes after the first branch.

> [!question] High given executive: out of 37 or out of 27?
> 37. Cover everything except the executive row.
---

# 41 Complete a table from counts

**Practice 25, Q11–12 · Stats 2.3, 00:00:06–00:03:38 · F1**

A café has 100 customers. Of the 60 who come in the morning, 45 buy coffee. Another 15 buy coffee in the afternoon. Compare coffee purchases overall and **given afternoon**. Test independence for coffee and morning.

## Put each number where it belongs

| Visit | Coffee | No coffee | Total |
|---|---|---|---|
| Morning | 45 | ? | 60 |
| Afternoon | 15 | ? | ? |
| Total | ? | ? | 100 |

The word **of** puts 45 inside the group of 60. Do not add it to 60. Work across one row or down one column at a time.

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

**Stats 2.3 · 00:03:38–00:06:26.** Out of everyone, $60/100=0.60$ buy coffee. Among afternoon customers only, $15/40=0.375$. The second answer cannot use 100: morning customers are no longer eligible.

**Stats 2.2 · 00:17:14.** Among morning visitors $45/60=0.75$ buy coffee. That differs from 0.60 overall. **The events are not independent.**

## What if I am given percentages rather than people?

**Stats 2.1, 00:06:25; Stats 2.2, 00:03:07 and 00:07:59 · Practice 24, Q12.** Of all staff, 40% work remotely, 25% are managers, and 10% do both.

| Ask | Working | Answer |
|---|---|---|
| Remote or manager? | $0.40+0.25-0.10$ | 55% |
| Remote given manager? | $0.10/0.25$ | 40% |

The second question restricts the group to managers.

> [!question] Why is afternoon coffee 15 out of 40, not 100?
> The afternoon condition removes all 60 morning visitors.
---

# 42 Complete a table from a given probability

**Stats 2.2, 00:13:12 and Stats 2.3, 00:02:32, 00:05:30–00:06:26**

The café table on page 41 uses subtraction. Here the missing count comes from a **given probability**. These are the lecture’s MBA counts with cells covered up to practise the reverse question.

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

## Test independence from the table

**Stats 2.2, 00:17:14 and 00:18:49 · Practice 25, Q12**

In the café question, $P(\text{coffee})=60/100$ and $P(\text{morning})=60/100$. If the events were independent, both would occur with probability $0.6(0.6)=0.36$. The actual joint share is $45/100=0.45$. The two numbers differ, so the events are not independent.

> [!question] Only 21 people are left across two blanks. Can I split them?
> Not yet. Find another condition or leave the split open.
---

# 43 Bayes and counting

## They give one direction and ask for the other

**Stats 2.4 · 00:00:03–00:02:30, 00:02:45–00:09:17 · F1, Bayes**

A test is positive for 96% of people who are pregnant. The question asks: **of those who test positive, how many are pregnant?** The first percentage starts inside the pregnant group. The question starts inside the positive group.

Use the lecture’s group of 1,000. Ten per cent are pregnant. A positive result occurs in 5% of the other group.

| Start with | People | Positive | Negative |
|---|---|---|---|
| Pregnant | 100 | $0.96(100)=96$ | 4 |
| Not pregnant | 900 | $0.05(900)=45$ | 855 |
| Total | 1,000 | **141** | 859 |

Keep only the positive column. **$96/141\approx68.1\%$**. Even a small false-positive rate contributes 45 people because the second group starts nine times larger.

**Sample 3(d) · Revision 01:51:19. Same rule with probabilities.** Machine A makes half the parts. Of its parts, 6% are defective. Overall 4% are defective. Let D mean defective.

$$P(A\mid D)=\frac{P(D\mid A)P(A)}{P(D)}=\frac{0.06(0.5)}{0.04}=0.75.$$

**What if the bottom number is missing?** Stats 2.4, 00:10:26. For three hospitals, multiply each hospital’s share by its own suit rate. Add all three for the denominator. Hospital 1’s share of suits is

$$\frac{0.50(0.001)}{0.50(0.001)+0.30(0.005)+0.20(0.008)}=\frac{0.0005}{0.0036}\approx13.89\%.$$

## How many choices are there?

**Stats 2.4 · 00:14:37–00:20:48 · Worksheet counting · F1**

| Wording | What changes the answer? | Working |
|---|---|---|
| Two letters then four digits, repeats allowed | Each slot still has all choices | $26^2\times10^4=6{,}760{,}000$ |
| Visit A, B and C once each | Each stop removes one option | $3!=3\times2\times1=6$ |
| Serve 3 of 5 customers in order | ABC and BAC count separately | $5\times4\times3=60$ permutations |
| Choose just the group of 3 | ABC and BAC are the same group | $60/3!=10$ combinations |

The word “choose” alone does not decide it. Ask whether swapping two chosen people creates a different outcome.

> [!question] Why is the denominator 141 rather than 100?
> The question starts with all positive tests, including 45 false positives.
---

# 44 Fraud alerts: reverse a probability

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

# 45 Discrete probability, CDF and mean

**Stats 3.1 · 00:00:03–00:08:04 · F1, Distributions**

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

## Expected value and variance from a table

**Stats 3.1 · 00:08:04–00:13:15 · Practice 28, Q4**

Multiply each possible value by its probability. Add the products **before** filling in the final column. That total, 1.1, is the mean $\mu$.

| x | Probability p | $xp$ | $x-1.1$ | $(x-1.1)^2p$ |
|---|---|---|---|---|
| 0 | 0.2 | 0 | −1.1 | 0.242 |
| 1 | 0.5 | 0.5 | −0.1 | 0.005 |
| 2 | 0.3 | 0.6 | 0.9 | 0.243 |
| Total | **1** | **1.1** | | **0.490** |

**Variance = 0.49. Standard deviation = 0.7.** The long-run average can be 1.1 even though no single outcome can be 1.1.

**Discrete uniform** (Stats 3.1, 00:13:15–00:17:08; Practice 28, Q5–6). A fair die has $6-1+1=6$ equally likely integers. $P(X\le4)=4/6$. The mean is $(1+6)/2=3.5$ and the standard deviation is $\sqrt{(6^2-1)/12}\approx1.71$. The extra 1 in the count includes both endpoints.

> [!question] Should a CDF column add to one?
> No. Its entries already include the earlier probabilities.
---

# 46 Binomial probabilities and counts

**Stats 3.1 · 00:17:08, 00:19:44, 00:26:20 · F2, Binomial**

One car is either late or not late. That is one **Bernoulli trial**. Count the late cars in a fixed batch and you have a **binomial** question if each car has the same probability of being late and the trials are independent.

**Before calculating**, name the event you count as success. “Success” can mean a late car. Write the number of trials $n$, the chance of that event $\pi$, and the required count $x$. Here $\pi$ is a probability, not the circle constant.

## Exactly two late cars

**Stats 3.1 · 00:24:30–00:26:20 · Oil change shop**

There are 12 cars, each late with probability 0.10. Exactly 2 late means the other **10** must be on time.

| Part of the formula | Why it is there | Value |
|---|---|---|
| $\dfrac{12!}{2!10!}$ | Which two cars were late? | 66 |
| $0.10^2$ | Both chosen cars late | 0.01 |
| $0.90^{10}$ | All ten others on time | 0.34868… |

Multiply the three factors: **$P(X=2)\approx0.2301$**. For just the expected number and spread you do not need to list all possible counts.

## “At least” includes the boundary

**Stats 3.1 · 00:27:06–00:30:28 · Four patients, each with probability 0.2 of being uninsured**

| Number uninsured | Exactly | Running total |
|---|---|---|
| 0 | 0.4096 | 0.4096 |
| 1 | 0.4096 | 0.8192 |
| 2 | 0.1536 | 0.9728 |
| 3 | 0.0256 | 0.9984 |
| 4 | 0.0016 | 1.0000 |

**At most 1:** read 0.8192. **At least 2:** remove only 0 and 1, so $1-0.8192=0.1808$. Subtracting the running total at 2 would remove the very outcome you must include.

## Expected number and standard deviation

**Sample 4(a) · Revision 01:59:52–02:03:31**

Ten customers, 20% chance each pays by Amex. Mean $n\pi=10(0.2)=2$ customers. Standard deviation $\sqrt{n\pi(1-\pi)}=\sqrt{10(0.2)(0.8)}\approx1.265$ customers. The question asks for counts, not the probability of exactly two.

> [!question] What is the exponent on 0.90 for exactly two late cars?
> 10. The ten other cars must be on time.
---

# 47 At least, more than and middle areas

**Stats 3.1, 00:27:06–00:30:28**

## Does the boundary count?

Use the four-patient question on page 46. Let X count uninsured patients. The running total $F(k)$ includes k. In this example $F(1)=0.8192$ and $F(2)=0.9728$.

| Wording | Keep these counts | Probability |
|---|---|---|
| Fewer than 2 | 0, 1 | $F(1)=0.8192$ |
| At most 2 | 0, 1, 2 | $F(2)=0.9728$ |
| More than 2 | 3, 4 | $1-F(2)=0.0272$ |
| At least 2 | 2, 3, 4 | $1-F(1)=0.1808$ |
| Anything except 2 | 0, 1, 3, 4 | $1-0.1536=0.8464$ |

## Is it the middle 90% or the 90th percentile?

**Stats 3.2, 00:15:45–00:19:16 and 00:21:37; Revision 02:05:41–02:07:50 · F2**

| What is shaded? | What remains on the right? | Which z? |
|---|---|---|
| Middle 90% | 5% on each side | Two cut-offs, −1.645 and 1.645 |
| Lowest 90% | 10% on the right | One cut-off, 1.282 |

**Practice 29, Q8.** Scores have mean 70 and standard deviation 10. The 90th percentile is $70+1.282(10)=82.82$. For the middle 90% of sample means in the fuel question, use **1.645** and the **standard error** instead. See page 50.

## Check which side the wording leaves out

**Stats 3.2, 00:18:46 · F2, first table.** For the **top 1%**, find 0.01 in the right-tail column. Read $z=2.326$. If the larger lecture table measures from the centre, look for $0.50-0.01=0.49$ instead. The two tables describe the same cut-off.

~~~text
left half               right half
     0.50              0.49          0.01
 ────────────────┬─────────────────┬─────
                 0               2.326
~~~

**Check only:** the upper 1% starts farther right than the upper 10%. So its cut-off must be larger than 1.282.

> [!question] What counts are excluded by “at least two”?
> Zero and one only. Keep two.
---

# 48 Uniform and normal distributions

**Stats 3.2 · 00:00:03–00:06:18 · F2, Continuous Uniform and Normal**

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

## Normal: draw the area before reading a table

**Stats 3.2 · 00:09:43–00:18:46**

The bell is symmetric about **its mean** $\mu$. Convert a score to standard deviations from that centre: $z=(x-\mu)/\sigma$. The standard normal Z has mean 0 and standard deviation 1.

![[afods43-normal.svg|490]]

**2024 question:** mean zero and $P(X>0.1)=0.05$. The matching left tail is also 0.05, so $P(-0.1<X<0.1)=0.90$. The matching endpoints are equally far from the **mean**. Opposite signs alone do not guarantee equal tails.

**Choose the next page.** For a percentage turned into a cut-off, see 47. For one score turned into a probability, see 49. For the average of several readings, see 50.

> [!question] Could the height of a continuous density exceed 1?
> Yes. Area gives probability, not height.
---

# 49 Read z-tables and recover a score

**Stats 3.2 · 00:14:11–00:18:46, 00:19:51–00:21:37**

First read the title on the table. A table that starts at the centre gives just the part between 0 and z. A cumulative table gives everything from the far left. F2 gives selected cut-offs, not the full table used here.

## John scored 86. What fraction scored below him?

The mean is 75 and the standard deviation is 7. The gap is $86-75=11$. How many sevens fit into 11? $z=11/7\approx1.57$.

~~~text
       all of this         plus this
        0.5000               0.4418
 ─────────────────────┬─────────────────┬──────────
                    mean               John
                    z = 0             z = 1.57
~~~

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

**Stats 3.2, 00:21:37 · Practice 29, Q8.** Mean 70, standard deviation 10. The 90th percentile has 10% above it. F2 gives $z=1.282$. Start at 70 and go $1.282(10)$ higher. **Score = 82.82**. On page 47 the middle 90% uses a different cut-off because 5% lies on each side.

> [!question] Is the chance of scoring at least 65 above or below half?
> Above. The cut-off is below the mean of 75.
---

# 50 Sampling and standard error

**Stats 3.3 · 00:00:01–00:04:50**

Imagine drawing a different sample tomorrow. The population has not changed, but the sample mean probably has. The **sampling distribution** describes the means you would get from repeated samples of that size.

| Word in the question | Meaning |
|---|---|
| Population, parameter | Everyone of interest and a fixed quantity about them, such as $\mu$ |
| Sample, statistic | The group observed and a number computed from it, such as $\bar x$ |
| Estimator, estimate | The rule you apply, then the particular number it produces |
| Sampling error | This estimate minus the true value |

**Stats 3.3 · 00:05:30–00:08:53.** An **unbiased** estimator is centred on the truth over repeats. Between unbiased estimators, the more **efficient** one varies less. **Consistency** asks whether the estimates close in on the truth as samples grow.

## One observation or the average of several?

**Stats 3.3 · 00:08:53–00:12:51 · F2, Sampling**

For one reading use $\sigma$. For the average of $n$ independent readings use the **standard error** $\sigma/\sqrt n$. **Practice 30, Q5:** $86.8/\sqrt5\approx38.82$; $86.8/\sqrt{20}\approx19.41$. Four times as many observations halve that spread. Standard error describes repeated means, not the error in one particular sample.

The **central limit theorem** explains why a mean can look roughly normal even when individual values do not. This assumes a finite mean and standard deviation (00:11:07). The lecture uses 30 as a rule of thumb, not a guarantee. For the normal population in the sample question, you can work with the mean of 16 observations.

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
> Here the population mean **27** is given. The means of different samples move around it. On page 52 you have a sample mean and ask which population targets are compatible with it. The centre of the interval changes.

> [!question] What is the centre of the 90% range in the fuel question?
> The given population mean, 27 mpg.
---

# 51 Hypotheses, tails, errors and power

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

# 52 Test a mean, p-values and intervals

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
> Here $n$ is missing. F2 gives the test statistic for a **known** sample size. The available recordings do not work through solving this question for $n$. Do not mistake the “four times as many” rule on page 50 for a solution to this question.

**Stats 4.1, 00:08:24.** When a result is inside the cut-offs, write “fail to reject” and say what the data did not establish. You have not proved the null.

> [!question] Is a p-value the probability that the null is true?
> No. It describes results at least as extreme assuming the null.
---

# 53 What changes the test decision?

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

# 54 Correlation and the t-test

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

# 55 Fit and interpret a regression line

**Stats 4.3 · 00:10:26–00:15:15 · F2, Regression**

A fitted line predicts y from x. In $\hat y=b_0+b_1x$, the hat means **predicted**. The intercept $b_0$ is the prediction at zero. The slope $b_1$ is the change in predicted y for **one extra unit of x**.

![[afods-line.svg|385]]

**Sample 4(d) · Revision 02:11:11–02:14:36.** The processor model gives watts as $15.73+0.032x$ for speed x in MHz. Each extra MHz adds 0.032 watts to the prediction. At 3000 MHz, $15.73+0.032(3000)=111.73$ watts. The intercept is 15.73 watts at 0 MHz. Zero MHz does not describe a working processor. The question gives no observed range.

For two price lines, the higher **slope** means a higher charge per unit. To compare the actual bills, put the **same requested usage** into each line. A higher starting charge can change which is cheaper. A prediction far outside the observed range is extrapolation.

## Fit the line from data

**Stats 4.3 · 00:16:15–00:23:15 · Practice 33, Q5**

For $x=1,2,3,4,5$ and $y=2,4,5,4,5$, the means are 3 and 4. Subtract these new means, as on page 54. The lecturer explains the formulas; the arithmetic below uses the practice question.

| x | y | $x-3$ | $y-4$ | Product | Squared x gap |
|---|---|---|---|---|---|
| 1 | 2 | −2 | −2 | 4 | 4 |
| 2 | 4 | −1 | 0 | 0 | 1 |
| 3 | 5 | 0 | 1 | 0 | 0 |
| 4 | 4 | 1 | 0 | 0 | 1 |
| 5 | 5 | 2 | 1 | 2 | 4 |
| Sum | | | | **6** | **10** |

Slope $b_1=SS_{xy}/SS_{xx}=6/10=0.6$. Intercept $b_0=4-0.6(3)=2.2$. The fitted line is **$\hat y=2.2+0.6x$**. At $x=6$ it gives 5.8, just outside the observed x range.

**Check only · Practice 33, Q12.** At the mean input, $x=3$, the fitted value is $2.2+0.6(3)=4$, the mean y. For the residuals and $R^2$, keep these five pairs and go to 56.

> [!question] Who charges more per mile?
> The company with the larger slope, not necessarily the higher starting fee.
---

# 56 Residuals and explained variation

**Stats 4.3, 00:19:44–00:22:42 and 00:24:57–00:29:49 · Practice 33, Q5 and Q9**

Page 55 gives the fitted line $\hat y=2.2+0.6x$. The mean of the observed y values is 4. How do you get the totals **2.4** and **6** if the question gives only the pairs?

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

- **How strong?** Use the magnitude of r. **Significant?** Use the test on page 54. With enough data even a small correlation can be significant.
- **Does one variable cause the other?** A fitted prediction alone does not establish cause (Stats 4.3, 00:13:50).
- **From a graph?** Read the y-value at zero for the intercept if visible. The slope describes the change in y for a unit increase in x (Stats 4.3, 00:10:26–00:11:29). An intercept can be mathematically clear but unrealistic in context.

> [!warning] Questions still missing a recorded method
> Minimum-gate circuits, IEEE relative error and solving a rejection question for sample size. The January checklist identifies the sample-size item but does not supply a worked solution.

> [!question] Does 60% explained mean 60% correct predictions?
> No. It refers to the share of variation in y explained by the line.
