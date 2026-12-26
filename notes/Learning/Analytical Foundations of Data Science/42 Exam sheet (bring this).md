---
topic: Exam notes to bring (with the printed formula sheet)
lecture: "all BUCI091H7 lectures + Revision Session; question types from the 2024-2026 papers (note 39); writing rules from GOV.UK, NN/g, Practical Typography, RStudio cheatsheets, Diataxis"
---
# Exam notes — Analytical Foundations of Data Science

**The question:** which method answers this question, and what are its steps?
**The answer:** find the question type below. Each one says when it applies, gives the steps, shows one worked example, and lists the usual slips.

> [!tip] How to use these notes in the exam
> 1. Read the exam question and decide which type it is **before** you open anything.
> 2. Go to that section and follow the steps.
> 3. Look formulas up on the formula sheet. The map below says which page each one is on.
> 4. At the end, check your answer against "Common slips".

**Where things are on the formula sheet**
- **Page 1:** descriptive statistics (mean, standard deviation, coefficient of variation, z-score, quartiles, covariance, correlation), odds, the probability laws, Bayes, permutations and combinations, and discrete distributions.
- **Page 2:** binomial, uniform and normal distributions, standard error, Type I and II errors, the z test statistic, regression, the t test for correlation, and $R^2$. At the bottom are two z tables: one for the middle area and one with critical values.

---

# Reading the question

Read the whole paper first, then start where it feels easiest (Rev 00:01:49–00:02:05). For each part, read the **instruction word** and the **marks** before you start.

## What the instruction words ask for

| The paper says… | What they want | Revision session |
|---|---|---|
| "compute", "find" | the number, with the working that gets you there | "write everything down … it helps us give you more points" (00:28:41) |
| "show your working" | **every** step; most marks are for the steps | 1(d) has more marks than 1(c) "to stratify people" (01:39:30) |
| "explain", "justify", "explain your reasoning" | a reason in words. A bare answer scores nothing | "a guess is not going to get any marks" (01:44:09) |
| "describe your general approach" | the method in a sentence **before** the numbers | |
| "write down … and explain how you constructed it" | the object plus one sentence. Don't compute anything extra | "only three marks … how much work you should be doing" (00:31:01) |
| "explain how you would compute … you do not need to compute it" | the steps in words, with no calculation | |
| "describe … of an $m\times n$ matrix" | the **general** case, not only the matrix on the page | "if it says in general, please describe it in general" (00:35:03) |
| "sketch" | rough, with a labelled axis; no ruler | "the keyword is a sketch" (01:46:34) |
| "interpret", "is it meaningful", "is it sensible" | a judgement plus the reason, in the story's units | "if you made a sensible statement … that's fine" (02:14:57) |
| marks: 1–3 | a short answer | |
| marks: 6–12 | several steps, set out in full | |

Also from the revision session:
- Write a one-line plan of what you're looking for before answering, e.g. the DNF rule (00:07:26).
- Re-check what you copied from the paper (00:16:04).
- Put units on answers (02:13:23).
- If you answer out of order, label each part clearly (02:16:17).

## Exam wording → which section to use

The wording below is taken from the real papers. Paper codes: **S** = sample, **24** = Jan 2024, **25** = Jan 2025, **J26** = Jan 2026, **A26** = Apr 2026.

**Question 1**

| Wording on the paper | Papers | Go to |
|---|---|---|
| "Find all satisfying assignments … by using an appropriate truth-table" | S, 25, J26 | Find all satisfying assignments |
| "Is the sentence ‘If … then …’ equivalent to ‘Either … or …’? Translate … truth-table" | A26 | Find all satisfying assignments (equivalence) |
| "Which of these boolean expressions are in DNF form? Give a very brief reason" | S, 25, A26 | Decide whether a formula is in DNF |
| "Write the formula … in full DNF" | J26 | Decide … or write it in DNF |
| "Compute $1101_2-0011_2$ … 4 bit positive binary values" | J26, A26 | Subtract two 4-bit binary numbers |
| "Find the decimal representation of the positive binary number $1001.1001_2$" | 25 | Convert between binary and decimal |
| "… decimal number represented by this word assuming it is a two's complement integer" | S | Read a two's complement word |
| "Compute the (single precision) IEEE 754 representation of … Show your working" | all five | Encode a number in IEEE 754 |

**Question 2**

| Wording on the paper | Papers | Go to |
|---|---|---|
| "Compute / Solve the following expressions involving matrices, vectors and scalars" | all five | Compute matrix and vector expressions |
| "Compute for each vector the corresponding eigenvalue. Describe your general approach" | J26, A26 | Find the eigenvalue of a given eigenvector |
| "Compute the eigenvector for the eigenvalue 9 using the method from the lecture" | 24 | Find the eigenvectors for a given eigenvalue |
| "Construct the matrix P / D and explain how you constructed it"; "Write down the matrix D" | S, 24, J26, A26 | Build P and D |
| "Explain how you would compute $P^{-1}$ using the method from the lecture" | J26, A26 | Build P and D (the $P^{-1}$ explanation) |
| "Does A have a spectral decomposition? In what way does it differ …?" | 24, 25 | Also know — matrices (spectral decomposition) |
| "Compute the matrix A" (from its eigendecomposition; take out the ⅓ first) | 25 | Compute matrix and vector expressions |
| "Describe the properties of the three matrices … of an $m\times n$ matrix" | S, 25 | Work with an SVD (to describe it) |
| "Compute the matrix M" / "largest absolute value in $M-M_1$ … why of interest?" | S, 25 | Work with an SVD |
| "Which two relationships must A, x, y and σ fulfill … what dimensions?" | 24 | Work with an SVD (missing σ or vector) |

**Question 3**

| Wording on the paper | Papers | Go to |
|---|---|---|
| "State the data type (categorical, discrete numerical, continuous numerical) and measurement level … explain your reasoning" | 24, 25, J26, A26 | State the data type and level |
| "Identify the data as time series or cross-sectional" | S | Also know — data and probability |
| "By considering the data type and measurement level, explain whether [mode / median / mean] is appropriate … if so, compute" | J26 | Choose and compute the mean, median and mode |
| "Compute the mean, median and mode"; "… mean and IQR. Are both sensible?" | 24, 25, A26 | Choose and compute the mean, median and mode |
| "Sketch a simple box plot … describe its shape" | S | Sketch a box plot |
| "Contingency table … some entries are missing … You are told $P(\cdot\mid\cdot)=\dots$. Fill in all missing entries" | 24, J26, A26 | Fill in a contingency table |
| "Construct a contingency table … Is it possible to complete? If not, complete as much as possible" | 25 | Fill in a contingency table |
| "Find the probability that … given that …" (the reverse of what's given) | S | Reverse a conditional probability |
| "How many different [plates] can be issued?" | S | Also know — data and probability (counting) |

**Question 4**

| Wording on the paper | Papers | Go to |
|---|---|---|
| "Sort the scatterplots … in order of their linear correlation. Explain" | J26, A26 | Sort scatterplots by correlation |
| "Explain whether or not it represents a CDF" | 25 | Also know — distributions and tests |
| "What hypotheses would you use to test for underfilling / to determine if the aim is met?" | 24, 25, J26, A26 | Write the hypotheses |
| "How many samples are needed to be able to reject at α = 0.05 if the true mean were …?" | 25, J26, A26 | Find the sample size needed to reject |
| "Define Type I and Type II errors for this scenario, and compare the costs" | 24 | Also know — distributions and tests |
| "… how many times would you expect to commit a Type I error?" | S | $\alpha\times$ the number of tests |
| "Which company charges more per [mile / day]?"; "Which company would you choose for …?" | J26, A26 | Read and compare straight lines |
| "Interpret the slope"; "Is the intercept meaningful?"; "Is it sensible to use this formula for …?" | S, 24 | Read and compare straight lines |
| "Estimate the regression equation [and $R^2$] from the image" | 25 | Read and compare straight lines; Also know ($R^2$) |
| "Normal with mean zero … $P(x>0.1)=0.05$, compute $P(-0.1<x<0.1)$" | 24 | Also know (normal symmetry) |
| "expected number … standard deviation" (a fixed number of yes/no trials) | S | Also know (binomial) + formula sheet |
| "standard error of the mean"; "within what interval … with 90 percent probability" | S | Also know (standard error) + the z table |

---

# Question 1 — Logic and binary

## Find all satisfying assignments with a truth table

Use this when asked for "all satisfying assignments", or whether two formulas are equivalent. A satisfying assignment is a row of 0s and 1s that makes the formula true.

1. Give the formula a name, e.g. $\psi$, and name each part ($\varphi_1$, $\varphi_2$, …).
2. Make one column per variable. Fill them by the block rule: the rightmost goes 0, 1, 0, 1; the next 0, 0, 1, 1; the next 0, 0, 0, 0, 1, 1, 1, 1.
3. Add a column for each negated variable, then one for each part.
4. Fill each part's column by looking for its easy case: where an AND is 1, or where an implication is 0.
5. Add a last column for the whole formula.
6. Answer in words: "The satisfying assignments are $A=1, B=0, C=1$ and …"

**The layout** (4.1, 00:22:50 and 00:23:15): variables first, then the helper columns, then the answer.

```text
  A  B  C │ ¬A  ¬B  ¬C │  φ1  φ2  φ3 │  ψ
  0  0  0 │            │             │
  0  0  1 │            │             │      C: 0,1,0,1,…   blocks of 1
  0  1  0 │            │             │      B: 0,0,1,1,…   blocks of 2
  0  1  1 │            │             │      A: 0,0,0,0,1,… blocks of 4
  1  0  0 │            │             │
  1  0  1 │            │             │
  1  1  0 │            │             │
  1  1  1 │            │             │
```

To check **equivalence**, put both formulas in one table. They are equivalent only if their last columns match in **every** row.

> [!example] Lecture example (4.1, 00:23:31): is $\neg X\vee Y$ the same as $X\to Y$?
> | X | Y | ¬X | ¬X ∨ Y | X → Y |
> |---|---|---|---|---|
> | 0 | 0 | 1 | 1 | 1 |
> | 0 | 1 | 1 | 1 | 1 |
> | 1 | 0 | 0 | 0 | 0 |
> | 1 | 1 | 0 | 1 | 1 |
>
> The last two columns match in every row, so the two formulas are equivalent.

**The connectives**

| X | Y | X ∧ Y (and) | X ∨ Y (or) | X ⊕ Y (exactly one) | X → Y (if… then) | X ↔ Y (same)* |
|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 1 | 1 |
| 0 | 1 | 0 | 1 | 1 | 1 | 0 |
| 1 | 0 | 0 | 1 | 1 | **0** | 0 |
| 1 | 1 | 1 | 1 | 0 | 1 | 1 |

*↔ is not in the recordings I have.

> [!warning] Common slips
> - An implication is false **only** when the left side is 1 and the right side is 0.
> - "If A then B" is not "A and B".
> - Copying the formula wrong from the paper. Check it before you start (Rev 00:16:04).

## Decide whether a formula is in DNF, or write it in DNF

DNF (disjunctive normal form) means groups joined by OR, where each group is letters joined by AND. A NOT may sit only on a single letter (4.2, 00:29:55).

**To decide**, check for any of these. If one is present, the formula is not in DNF:
- an XOR (⊕), an implication (→) or a biconditional (↔)
- a NOT in front of a bracket, like ¬(A ∧ B)
- an OR inside a group

A single group ($A\wedge B\wedge C$) and single letters joined by OR ($A\vee B\vee C$) **are** in DNF (Rev 00:09:12–00:10:26).

**To write a formula in full DNF** (4.2, 00:31:08):
1. Make its truth table.
2. For each row where it is 1, write one group. Use the letter if it's 1 in that row, or ¬letter if it's 0.
3. Join the groups with OR.

> [!example] Two true rows
> Rows $A=1,B=0,C=1$ and $A=1,B=1,C=0$ give $(A\wedge\neg B\wedge C)\vee(A\wedge B\wedge\neg C)$.

## Subtract two 4-bit binary numbers

Work column by column from the right, exactly as in decimal (Lecture 5 Part 1, 00:20:49).

1. In each column, take the bottom bit from the top bit.
2. If the top bit is too small, borrow 1 from the column on the left. Here it is worth **2**.
3. Keep the answer to 4 bits.
4. Check it by converting both numbers to decimal.

> [!example] Lecture example: 8 − 5
> ```text
> place value        8   4   2   1
> top (8)            1   0   0   0
> after borrowing    0   1   1   2    ← the 1 in the 8s column is passed right;
>                                       each step to the right is worth 2
> bottom (5)       − 0   1   0   1
>                  ───────────────
> answer (3)         0   0   1   1
> ```
> Column by column from the right: 2 − 1 = 1, 1 − 0 = 1, 1 − 1 = 0, 0 − 0 = 0. Check: 8 − 5 = 3 = `0011`.

## Convert between binary and decimal

Each place is worth twice the place to its right: … 8, 4, 2, 1, then ½, ¼, ⅛ after the point (Lecture 5 Part 2, 00:13:46).

- **Binary to decimal:** add up the place values where there is a 1. For example, $1001.1001_2 = 8+1+\tfrac12+\tfrac1{16} = 9.5625$.
- **Whole number to binary:** divide by 2 repeatedly. Read the remainders **from the bottom up** (Part 1, 00:12:00).
- **Fraction to binary:** multiply by 2 repeatedly. Write down the whole-number part, and carry on with the fraction only. Read the digits **from the top down** (Part 2, 00:16:09).

> [!example] Lecture examples: the two layouts
> ```text
> 123 to binary (÷ 2)              0.6875 to binary (× 2)
>  123 ÷ 2 = 61  rem 1  ↑           0.6875 × 2 = 1.375  → 1  ↓
>   61 ÷ 2 = 30  rem 1  │           0.375  × 2 = 0.75   → 0  │
>   30 ÷ 2 = 15  rem 0  │           0.75   × 2 = 1.5    → 1  │
>   15 ÷ 2 =  7  rem 1  │ read      0.5    × 2 = 1.0    → 1  │ read
>    7 ÷ 2 =  3  rem 1  │ upwards                              ↓ downwards
>    3 ÷ 2 =  1  rem 1  │
>    1 ÷ 2 =  0  rem 1  │           0.6875 = 0.1011₂
> 123 = 1111011₂
> ```

## Read a two's complement word

Use this when told the bits are a "two's complement integer" (Lecture 5 Part 2, 00:05:55).

1. Look at the first bit. If it's 0, the number is positive: convert as normal.
2. If it's 1, the number is negative. Flip every bit.
3. Add 1.
4. Convert to decimal and put a minus sign in front.

> [!example] Lecture layout (4 bits), then the sample paper
> ```text
> +2          0010           111…11101   (top bit 1: negative)
> flip        1101    flip   000…00010
> add 1     + 0001    add 1  000…00011  = 3
>             ────
> −2          1110           answer: −3
> ```

With 4 bits the range is −8 to +7. A carry out of the top bit is **not** an overflow. Overflow is when two positives give a negative, or two negatives give a non-negative (Part 2, 00:10:54).

## Encode a number in IEEE 754 single precision

The layout is: 1 sign bit, then 8 exponent bits, then 23 fraction bits (Lecture 5 Part 3). The exponent is stored with **127 added**. The 2026 papers print the hint "127 is 01111111".

```text
 ┌──────┬──────────────┬────────────────────────────┐
 │ sign │   exponent   │             fraction              │
 │ 1 bit│    8 bits    │             23 bits               │
 └──────┴──────────────┴────────────────────────────┘
  0 = +       e + 127      the bits after the leading 1
  1 = −                    (the 1 itself is not stored)
```

1. **Sign:** positive → 0, negative → 1.
2. **Binary:** write the number in binary. For the fraction part, use the multiply-by-2 method above.
3. **Normalise:** move the point to just after the first 1, giving $1.\text{something}\times2^{e}$.
4. **Exponent:** compute $e+127$ and write it as 8 bits. Take away 128, 64, 32, 16, 8, 4, 2 and 1 in turn, writing 1 when it fits and 0 when it doesn't.
5. **Fraction:** write the bits **after** the leading 1. Pad them with zeros to 23 bits. The leading 1 itself is not stored.
6. **Round:** if the binary repeats and the next bit is 1, add 1 to the last bit.
7. **Write it out** as `sign | exponent | fraction`.

> [!example] Lecture example (Part 3, 00:07:17): encode −0.75
> 1. Sign: negative, so **1**.
> 2. Binary: 0.75 × 2 = **1**.5, keep 0.5; 0.5 × 2 = **1**.0, done. So $0.75 = 0.11_2$.
> 3. Normalise: $0.11_2 = 1.1_2\times2^{-1}$.
> 4. Exponent: $-1+127 = 126 = 64+32+16+8+4+2$, which is `01111110`.
> 5. Fraction: the bit after the leading 1 is `1`, then 22 zeros.
> 6. Answer: `1 | 01111110 | 10000000000000000000000`.

> [!warning] Common slips
> - Adding 128 instead of 127.
> - Storing the leading 1.
> - Reading the multiply-by-2 bits from the bottom up. Read them **top down**.

## Also know — logic and numbers

- **Implication as OR:** $X\to Y$ means the same as $\neg X\vee Y$. The NOT goes on the **left** part (4.1, 00:20:48).
- **XOR as basics:** $X\oplus Y$ means the same as $(X\wedge\neg Y)\vee(\neg X\wedge Y)$ (4.1, 00:26:26).
- **De Morgan:** push the NOT inwards and **flip** the operator. $\neg(A\wedge B)=\neg A\vee\neg B$ (4.2, 00:14:29).
- **Absorption:** $A\vee(A\wedge B)=A$ (4.2, 00:02:42).
- **Consistent system:** several formulas that can all be true at once. Join them with AND and look for a true row (4.2, 00:19:34).
- **Ones' complement:** flip every bit. It has two zeros, `0000` and `1111` (Lecture 5 Part 2, 00:04:02).
- **Special exponents:** exponent 0 means zero or a subnormal (no leading 1). Exponent 255 means infinity or NaN, "not a number" (Part 3, 00:07:49).
- **Why rounding error happens:** numbers like 1/3 and 0.1 repeat forever in binary, so they get cut off. Subtracting two nearly equal numbers magnifies the error, which is called cancellation (Part 3, 00:11:34, 00:14:06).

---

# Question 2 — Matrices

## Compute matrix and vector expressions

Write the left matrix on the left and the next one above and to its right. The answer goes in the gap between them (3.1, 00:08:38).

```
              [  B  ] [  C  ]
     [  A  ]  [ AB  ] [ ABC ]
```

1. Check the sizes. An $m\times n$ times an $n\times p$ gives an $m\times p$. The inner numbers must match.
2. Each entry is a row of the left matrix times a column of the matrix above: multiply the pairs and add.
3. Write each of these sums out. Use big minus signs (Rev 00:26:33).
4. For three matrices, put the third one above and to the right of the second. Its answer goes underneath it (Rev 00:27:06).

> [!example] Felix's chain (Rev 00:27:06)
> ```
>               [ 1 -2]   [-4  3]
>               [-4 -1]   [-4  1]
>    [-1  0]    [-1  2]   [ -4  -1]
>    [-3 -3]    [ 9  9]   [-72  36]
> ```
> For example, the 9 in the middle is $(-3)(1)+(-3)(-4) = -3+12$.

**Matrix times vector** uses the same layout: the vector goes above and to the right (Rev 00:24:31).

> [!example] Sample paper 2(a)ii
> ```text
>                  [ -3 ]
>                  [ -1 ]
>                  [  3 ]
>   [  3  3 -3 ]   [ -21 ]   ← 3(−3) + 3(−1) + (−3)(3) = −9 − 3 − 9
>   [ -2  2 -3 ]   [  -5 ]   ← (−2)(−3) + 2(−1) + (−3)(3) = 6 − 2 − 9
> ```

A dot product gives **one number**: multiply matching entries and add. A number in front can be applied at the end (1.1, 00:17:06; Rev 00:22:47).

## Find the eigenvalue of a given eigenvector

Use this when the eigenvectors are given and you need the eigenvalues. By definition, $A\mathbf v=\lambda\mathbf v$ (2.3, 00:04:25).

1. Compute $A\mathbf v$.
2. Compare it with $\mathbf v$, entry by entry. The eigenvalue $\lambda$ is the number you multiply $\mathbf v$ by to get $A\mathbf v$.
3. Check that the same number works for **every** entry.
4. Write "$\lambda_1 = \dots$" for each vector.

> [!example] Numbers mine
> $A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$ and $\mathbf v=(1,-1)$. Then $A\mathbf v=(2-1,\ 1-2)=(1,-1)=1\cdot\mathbf v$, so $\lambda=1$.

## Find the eigenvectors for a given eigenvalue

Use this when the eigenvalue is given and you need the eigenvectors (2.3, 00:09:38).

1. Subtract $\lambda$ from the **diagonal entries only**. This gives $A-\lambda I$.
2. Write it with a zero right-hand side and reduce it with Gauss–Jordan.
3. You will get a row of zeros. One variable is therefore free: call it $t$.
4. Write the set of eigenvectors, e.g. "all $t(1,1)$ with $t\ne0$". For one concrete eigenvector, take $t=1$.
5. Check that $A\mathbf v=\lambda\mathbf v$.

**Gauss–Jordan** (2.2, 00:11:16): divide the pivot row so the pivot becomes 1. Then clear the rest of that column, above and below, by taking multiples of the pivot row away. Move on to the next pivot.

> [!example] Numbers mine: $A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$, $\lambda=3$
> ```text
>  (A − 3I | 0)       R1 ÷ (−1)          R2 − R1
>  [ −1   1 | 0 ]    [ 1  −1 | 0 ]     [ 1  −1 | 0 ]    x1 − x2 = 0
>  [  1  −1 | 0 ] →  [ 1  −1 | 0 ]  →  [ 0   0 | 0 ]    ← zero row: x2 is free, call it t
>
>  x2 = t, x1 = t   →   eigenvectors t(1, 1), t ≠ 0;   with t = 1:  v = (1, 1)
> ```
> Check: $A(1,1)=(3,3)=3\,(1,1)$.

> [!warning] Common slips
> - For $\lambda=-2$, you **add** 2 to the diagonal.
> - The zero vector is never an eigenvector.

## Build P and D, and explain how to get P⁻¹

Use this for $A=PDP^{-1}$ (3.2, 00:08:31).

- **P:** "the eigenvectors, as columns, in the order $\mathbf v_1, \mathbf v_2, \mathbf v_3$."
- **D:** "a diagonal matrix the same size as $A$. The eigenvalues are on its diagonal, in the same order as the columns of $P$, and every other entry is 0."
- **P⁻¹, explained** (3.1, 00:25:45): "Write $P$ and the identity matrix side by side, $(P\mid I)$. Apply Gauss–Jordan row operations until the left side becomes $I$. The right side is then $P^{-1}$. If the left side cannot become $I$, then $P$ has no inverse."

> [!example] $(P\mid I)$ by hand (numbers mine)
> ```
> [1  1 | 1 0]   R2−R1 →  [1  1 |  1  0]   R2÷(−2) → [1 1 | 1   0 ]   R1−R2 → [1 0 | ½  ½]
> [1 −1 | 0 1]            [0 −2 | −1  1]             [0 1 | ½  −½]            [0 1 | ½ −½]
> ```
> So $P^{-1}=\begin{pmatrix}\tfrac12&\tfrac12\\\tfrac12&-\tfrac12\end{pmatrix}$. Check that $PP^{-1}=I$.

For a 2 × 2 matrix you can also use the shortcut: swap the two diagonal entries, negate the other two, and divide by $ad-bc$ (3.1, 00:26:05).

If a question only asks you to "write down D" for 3 marks, don't compute $P$ (Rev 00:31:01).

## Compute a power such as A⁵

If $A=PDP^{-1}$, then $A^k=PD^kP^{-1}$ (3.2, 00:19:19).

1. Raise each diagonal entry of $D$ to the power $k$.
2. Multiply out $P\,D^k\,P^{-1}$.

For $A^5+3A^3$, compute $P\,(D^5+3D^3)\,P^{-1}$.

## Work with a singular value decomposition (SVD)

**To describe it** (3.3, 00:09:01), write about the general $m\times n$ case, not only the matrices given (Rev 00:34:44):

> $U$ is a square $m\times m$ orthogonal matrix ($U^TU=I$). Its columns are the left singular vectors. $\Sigma$ is an $m\times n$ rectangular diagonal matrix. Its diagonal holds the singular values in order, and every other entry is 0. $V$ is a square $n\times n$ orthogonal matrix. Its columns are the right singular vectors, which means they are the rows of $V^T$. Each set $(\mathbf u_i, \mathbf v_i, \sigma_i)$ belongs together: $M\mathbf v_i=\sigma_i\mathbf u_i$.

Then add the picture. Felix: "I'm happy if you draw me a picture like this" (Rev 00:43:51). Σ has the same size as $M$, and the sizes of $U$ and $V$ follow from that (Rev 00:36:26).

```text
    M      =       U            Σ            Vᵀ
  (m×n)          (m×m)        (m×n)        (n×n)
               ┌ u1 u2 … ┐  ┌ σ1        ┐  ┌ — v1ᵀ — ┐
               │ │  │    │  │    σ2     │  │ — v2ᵀ — │
               └ │  │    ┘  └  0    0    ┘  └    …    ┘

  triple i:  column i of U   +   σi   +   row i of Vᵀ
```

**To compute M** (Rev 00:45:00):
1. Use $M=\sigma_1\mathbf u_1\mathbf v_1^T+\sigma_2\mathbf u_2\mathbf v_2^T+\dots$
2. Columns of $U$ that have no matching $\sigma$ drop out.
3. Take a common factor out of each vector, so whole numbers are left.
4. Each $\mathbf u\mathbf v^T$ is a column times a row: entry $(i,j)$ is $u_i\times v_j$. Felix uses the product layout for it: $\mathbf v^T$ above, $\mathbf u$ on the left (Rev 00:53:39).

> [!example] Felix's layout (sample paper, $\mathbf u_1=(0,1,-1)$, $\mathbf v_1^T=(-1,\ 1)$, scalars taken out)
> ```text
>              [ −1   1 ]    ← v1ᵀ
>    [  0 ]    [  0   0 ]    ← 0×(−1), 0×1
>    [  1 ]    [ −1   1 ]    ← 1×(−1), 1×1
>    [ −1 ]    [  1  −1 ]    ← (−1)×(−1), (−1)×1
>     u1          u1 v1ᵀ
> ```

**When a singular value is set to zero:** its term disappears. $M-M_1$ is the dropped term. Its largest absolute entry measures how good the approximation $M_1$ is (3.3, 00:21:42; Rev 01:06:26).

**To find a missing σ:** compute $A\mathbf v$. It equals $\sigma\mathbf u$ (3.3, 00:02:00).

## Also know — matrices

- **Length:** $\lVert\mathbf x\rVert=\sqrt{\mathbf x\cdot\mathbf x}$. **Distance between points:** $\lVert\mathbf a-\mathbf b\rVert$ (1.2).
- **Angle:** $\cos\theta=\dfrac{\mathbf x\cdot\mathbf y}{\lVert\mathbf x\rVert\,\lVert\mathbf y\rVert}$. A positive dot product means under 90°, zero means exactly 90°, negative means over 90° (1.2, 00:18:14).
- **Order matters:** $AB$ is usually not $BA$ (3.1, 00:15:35).
- **Three cases after Gauss–Jordan:** only 1s on the diagonal means one solution. A row of zeros with a non-zero right side means no solution. Zero rows with leftover variables mean infinitely many solutions (2.2, 00:17:42).
- **Triangular or diagonal matrix:** its eigenvalues are its diagonal entries (2.3, 00:18:06).
- **Spectral decomposition:** a symmetric matrix ($a_{ij}=a_{ji}$) has an orthogonal $P$, so $A=PDP^T$ (3.2, 00:11:46).
- **Singular values** are the square roots of the eigenvalues of $A^TA$ (3.3, 00:05:22).

---

# Question 3 — Data and probability

## State the data type and level of measurement

Give **both**, each with a reason. A bare answer is marked as a guess (Rev 01:44:18).

**Data type** (Stats 1.1, 00:07:39):
- **Categorical:** labels, with no arithmetic.
- **Discrete numerical:** counts: 0, 1, 2, …
- **Continuous numerical:** measured, so it can take any value in a range.

**Level of measurement** (Stats 1.1, 00:12:02). This is the lecture's flowchart (slide 2-15):

```mermaid
flowchart LR
    Q1{"Natural order?"} -->|no| N["NOMINAL<br/>counting only"]
    Q1 -->|yes| Q2{"Equal, meaningful gaps?"}
    Q2 -->|no| O["ORDINAL<br/>+ rank order"]
    Q2 -->|yes| Q3{"Does 0 mean none?"}
    Q3 -->|no| I["INTERVAL<br/>+ sums, differences"]
    Q3 -->|yes| R["RATIO<br/>everything"]
```

> [!example] Model answers
> - "Speed in km/h: continuous numerical, ratio. It is measured, and 0 km/h means no speed."
> - "Engine type: categorical, nominal. These are labels with no order."
> - Temperature in °C is interval, because 0 °C is not "no temperature".
> - The lecture's own table lists age in whole years as discrete.

## Choose and compute the mean, median and mode

First, check which averages the level of measurement allows (Stats 1.1):
- **nominal:** mode only
- **ordinal**, such as price bands: mode and median
- **interval or ratio:** mode, median and mean

1. **Mode:** the most frequent value.
2. **Median:** sort the values. Take the one at position $(n+1)/2$, or the average of the middle two. In a frequency table, use running totals to find that position.
3. **Mean:** add the values and divide by how many there are. In a frequency table, use $\sum f x\div\sum f$.
4. Say whether each one is sensible. With skew or outliers, the median describes the data better than the mean.

## Sketch a box plot and describe its shape

A box plot draws the five numbers: minimum, $Q_1$, median, $Q_3$, maximum (Stats 1.3, 00:28:20). A sketch is enough, with no ruler needed (Rev 01:46:28).

1. Draw an axis, mark the five values, and **label it**.
2. Draw the box from $Q_1$ to $Q_3$, with a line at the median.
3. Draw whiskers out to the minimum and the maximum.
4. Move the median far enough off-centre to show the shape (Rev 01:50:21).
5. Name the shape, with the reason: a median to the right of the centre means skewed **left**.

> [!example] David's sketch (sample paper: 42, 61, 77, 85, 96)
> ```text
>                        ┌───────────────┬───────┐
>     ───────────────────┤               │       ├───────────
>                        └───────────────┴───────┘
>     ├──────────────────┼───────────────┼───────┼──────────┤  Score
>     42                 61              77      85         96
> ```
> Skewed left: the median is to the right of the centre.

## Fill in a contingency table with missing entries

A contingency table counts how many fall in each row-and-column combination (Stats Sec 2.3, 00:00:06).

1. Redraw the **whole** table, totals included.
2. Use the totals: every row adds up to its row total, every column to its column total, and everything to the grand total.
3. Turn each given probability into a count. The **condition**, the part after the bar, is the total you divide by. So $P(\text{Youth}\mid\text{Hardback})=\tfrac12$ means Youth-and-Hardback $=\tfrac12\times$ the Hardback total.
4. Fill in whatever you can, then repeat steps 2 and 3.
5. Check every row and column sum.
6. For any conditional probability from the table: divide the cell by the total of the **condition's** row or column.

> [!example] Lecture example (Sec 2.3, 00:05:30)
> ```text
>                  Low   Medium   High │ Total
>  Full time       210     20       5  │  235
>  Part time        64     17       7  │   88
>  Executive  ▶      6     16     [15] │ [37]  ◀ the condition is "Executive":
>  ────────────────────────────────────┼──────     divide by its total
>  Total           280     53      27  │  360
> ```
> $P(\text{High}\mid\text{Executive})=15/37=0.405$. Divide by 37, not by the grand total of 360.

## Reverse a conditional probability (Bayes)

Use this when you're given $P(D\mid A)$ but asked for $P(A\mid D)$ (Stats Sec 2.4).

1. Name the events in words, e.g. "A = made on machine A; D = defective".
2. Write every given fact as a probability, with the bar the right way round.
3. Write down what is asked.
4. Use Bayes from the formula sheet. If $P(D)$ is not given, its bottom line is $P(D\mid A)P(A)+P(D\mid A')P(A')$.
5. Substitute, compute, and say what it means in one sentence.

> [!example] Lecture example (Sec 2.4, 00:07:20)
> $P(\text{pregnant})=0.1$, $P(\text{positive}\mid\text{pregnant})=0.96$, $P(\text{positive}\mid\text{not})=0.05$.
> $P(\text{pregnant}\mid\text{positive})=\dfrac{0.096}{0.096+0.045}=0.68$.

## Also know — data and probability

- **Time series:** one thing measured at regular times. **Cross-sectional:** many things at one point in time (Stats 1.1, 00:09:00).
- **Quartiles:** $Q_1$ is the median of the lower half and $Q_3$ the median of the upper half. IQR $=Q_3-Q_1$ (Stats 1.3, 00:25:00).
- **Outliers:** more than 2 standard deviations from the mean is unusual, and more than 3 is an outlier. The box-plot fences are $1.5\times$IQR beyond the quartiles (Stats 1.3, 00:22:05, 00:28:20).
- **Skew is named by its tail.** With right skew, mode < median < mean. On a box plot, a median to the right of the centre means skewed **left** (Stats 1.2, 1.3).
- **Chebyshev:** at least $1-1/k^2$ of any data lies within $k$ standard deviations. For normal data it's 68%, 95% and 99.7% for 1, 2 and 3 standard deviations (Stats 1.3, 00:18:30).
- **Complement:** $P(\text{not }A)=1-P(A)$. **Independent** means $P(A\mid B)=P(A)$ (Sec 2.2).
- **Tree diagram:** the first branches are plain probabilities and the second are conditional. Multiply along a path (Sec 2.3, 00:07:23). The lecture's fund example (44 funds) is below. The leaves add up to 1.

```mermaid
flowchart LR
    S(("44 funds")) -- "P(Bond) = 21/44" --> B["Bond"]
    S -- "P(Stock) = 23/44" --> T["Stock"]
    B -- "P(Low | Bond) = 11/21" --> BL["Bond and Low = 11/44 = .25"]
    B -- "P(Med | Bond) = 7/21" --> BM["Bond and Med = 7/44"]
    B -- "P(High | Bond) = 3/21" --> BH["Bond and High = 3/44"]
    T -- "P(Low | Stock) = 3/23" --> TL["Stock and Low = 3/44"]
    T -- "P(Med | Stock) = 9/23" --> TM["Stock and Med = 9/44"]
    T -- "P(High | Stock) = 11/23" --> TH["Stock and High = 11/44"]
```
- **Counting:** multiply the choices for each position. If the order matters it's a permutation; if not, a combination (Sec 2.4).

---

# Question 4 — Distributions, tests and lines

## Sort scatterplots by correlation

The correlation $r$ runs from −1 to +1 (Stats 1.3, 00:32:00).

```text
  r ≈ −1        r < 0, loose     r ≈ 0          r > 0, loose     r ≈ +1
  •              •   •           •    •             •  •              •
    •             •  •  •          •  •  •         •  •  •           •
      •          •   •   •        •   •  •      •  •   •          •
        •              •  •        •  •  •      •  •             •
  tight fall     loose fall       no pattern     loose rise       tight rise
```

1. Look at the **direction**: falling means negative, rising means positive.
2. Look at **how tight** the points are: a tight line is near ±1, a loose cloud is near 0.
3. Put the plots in the order asked, giving one reason per plot.

Correlation measures straight-line patterns only, and it does not show cause.

## Write the hypotheses

The null hypothesis $H_0$ always contains the "equals" part. The company's worry decides the other one (Stats Sec 4.1, 00:15:21).

| The worry | $H_0$ | $H_1$ | Reject (α = 0.05) |
|---|---|---|---|
| too low: "underfilling", "not less than 500" | $\mu\ge500$ | $\mu<500$ | $z\le-1.645$ |
| too high: "at most 1 minute", "no more than" | $\mu\le1$ | $\mu>1$ | $z\ge+1.645$ |
| either way: "exactly 500", "on target" | $\mu=500$ | $\mu\ne500$ | $|z|\ge1.96$ |

For other values of α, use the critical-value table on page 2 of the formula sheet.

**Where the rejection region sits** (the same pictures are on page 2 of the formula sheet):

```text
  LEFT-TAILED  (H1: μ < μ0)      TWO-TAILED  (H1: μ ≠ μ0)       RIGHT-TAILED  (H1: μ > μ0)
        .-"""-.                         .-"""-.                         .-"""-.
      /         \                     /         \                     /         \
  ███/           \___           ███/           \███           ___/           \███
  reject │                       reject │         │ reject                   │ reject
      −1.645                        −1.96     +1.96                       +1.645
```

## Find the sample size needed to reject

> [!note] Not from the lecture
> No recording shows this method. It rearranges the z formula from the formula sheet.

1. Write the hypotheses and find the critical $z$ from the table above.
2. If the **variance** is given, take its square root to get $\sigma$.
3. Put the "true" mean in place of $\bar x$ in $z=\dfrac{\bar x-\mu_0}{\sigma/\sqrt n}$.
4. Solve for $\sqrt n$. Square it, and **round up** to a whole number.

> [!example] Target 500 g, true mean 495 g, σ = 5, left-tailed
> You need $\dfrac{495-500}{5/\sqrt n}\le-1.645$. That means $\sqrt n\ge1.645$, so $n\ge2.71$, so **n = 3**.

## Test a mean with z

Use this when $\sigma$ is known (Stats Sec 4.2).

1. State $H_0$ and $H_1$.
2. Choose α and look up the critical value.
3. Compute $z=\dfrac{\bar x-\mu_0}{\sigma/\sqrt n}$.
4. If $z$ is beyond the critical value, reject $H_0$.
5. Say what this means in the story's own words.

> [!example] Lecture example (Sec 4.2, 00:04:27)
> $\mu_0=216$, $\sigma=0.023$, $n=50$, $\bar x=216.007$. The standard error is $0.023/\sqrt{50}=0.003253$, so $z=0.007/0.003253=2.152$. Right-tailed: $2.152>1.645$, so reject.

"Fail to reject" does not mean $H_0$ is proved (Sec 4.1, 00:08:24).

## Read and compare straight lines

A line is $y=b_0+b_1x$ (Stats Sec 4.3, 00:10:26).

```text
   y │                 ╱
     │               ╱ │ rise           slope b1 = rise ÷ run
     │             ╱───┘                  = change in y per 1 unit of x
     │           ╱  run
     │         ╱
     │       ╱
     │     ╱
     │   ╱
  b0 ●╱                                intercept b0 = y where the line
     │                                   crosses the y-axis (x = 0)
     └──────────────────────────── x
     0
```

- **Slope $b_1$:** how much $y$ changes for each extra 1 unit of $x$. "Charges more per mile" means the bigger slope.
- **Intercept $b_0$:** the value of $y$ when $x=0$. It is meaningful only if $x=0$ is realistic and inside the data.
- **To choose between two lines** for a given $x$: put $x$ into both, compare them, and give the units.
- **Far outside the data** (extrapolating): say it is not reliable, and why.

> [!example] Lecture example (Sec 4.3, 00:11:29)
> Rent = 150 + 1.05 × square feet. Each extra square foot adds **\$1.05** a month. The \$150 at 0 square feet is not meaningful: "you wouldn't be renting a room which has no space".

## Also know — distributions and tests

- **Binomial** needs a fixed number of trials $n$, two outcomes, the same chance π each time, and independent trials. Its mean is $n\pi$ (Sec 3.1, 00:26:20).
- **"At least k"** equals $1-P(\text{at most }k-1)$ (Sec 3.1, 00:27:06).
- **A valid CDF** never goes down, and runs from 0 up to 1 (Sec 3.1, 00:06:49).
- **Normal distribution:** it is symmetric, so $P(x>a)=P(x<-a)$. The chance of any single exact value is 0 (Sec 3.2).
- **Standard error** is $\sigma/\sqrt n$. To halve it you need four times the sample. The mean of 30 or more values is close to normal (the central limit theorem) (Sec 3.3).
- **Type I error:** rejecting $H_0$ when it is true. **Type II error:** keeping $H_0$ when it is false. Describe both in the story's words and compare their costs (Sec 4.1).
- **Is a correlation real?** Use $t=r\sqrt{\frac{n-2}{1-r^2}}$ with $n-2$ degrees of freedom (Sec 4.3, 00:04:08).
- **$R^2$** is the share of the variation the line explains. It is near 1 when the points hug the line (Sec 4.3, 00:24:57).

---

# Mistakes I make

| What I do wrong | The check that catches it |
|---|---|
| write $0-(-4)$ as $-4$ | minus a negative is **plus** |
| write $-16\div(-16)$ as 0 | anything divided by itself is **1** |
| write $(-2)\times(-2)$ as $-4$ | negative times negative is **positive** |
| rewrite $a\to\neg d$ as $a\vee\neg d$ | the NOT goes on the left part: $\neg a\vee\neg d$ |
| use De Morgan without flipping the operator | ¬(A ∧ B) becomes ¬A **∨** ¬B |
| guess the variable columns in a truth table | block lengths 1, 2, 4 from the right |
| give answers without labels | write "$\lambda_1 = \dots$", "$n = \dots$" |
| *(add mistakes from the January 2026 attempt)* | |
