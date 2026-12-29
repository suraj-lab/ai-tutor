---
topic: "Analytical Foundations of Data Science | Open-book exam guide"
lecture: "BUCI091H7: LA 1.1–3.3, Logic 4.1–4.2, Lecture 5 Parts 1–3, Statistics 1.1–4.3 and Revision Session EVENING"
aliases: [AFoDS exam guide]
---
# 01 Find the question · Logic, numbers and matrices

**Analytical Foundations of Data Science · BUCI091H7 · Two hours**

Read the question right to the end. Underline what you have to hand in. “Find **one** eigenvector” and “find **all** eigenvectors” start the same way, but stop at different places.

**In Obsidian**, tap a heading below. **On paper**, use the bold section numbers at the top of each sheet. They stay the same if your printer moves a page break. Statistics starts at [[#02 Find the question · Data and statistics]].

| What does the question ask you to do? | Where to look |
|---|---|
| Translate “if”, “either”, “both”; find all satisfying assignments; check equivalence | [[#03 Truth tables]] |
| Decide if it is DNF, write full DNF, simplify, check consistency | [[#04 Boolean laws and DNF]] |
| Convert a positive number, add, subtract, borrow across zeros | [[#05 Binary arithmetic]] |
| Read a signed word, explain overflow, convert a fraction | [[#06 Signed numbers and fractions]] |
| Encode or read a 32-bit float, explain rounding | [[#07 IEEE 754]] |
| Compare distances, angles or directions | [[#08 Vectors and geometry]] |
| Scale, add, transpose, transform a vector | [[#09 Matrices and vectors]] |
| Check dimensions, evaluate a product or a chain | [[#10 Matrix products]] |
| Solve equations by elimination or back substitution | [[#11 Systems of equations]] |
| Reduce a matrix, label row operations, describe all solutions | [[#12 Gauss–Jordan]] |
| Find an inverse or explain how to compute it | [[#13 Inverses]] |
| Given a vector find its eigenvalue, or the other way round | [[#14 Eigenvectors and eigenvalues]] |
| Construct P and D, raise A to a power, explain spectral decomposition | [[#15 Eigendecomposition and powers]] |
| State both singular-vector equations, find σ, give dimensions | [[#16 Singular values and SVD]] |
| Rebuild M, drop a term, explain the error or PCA | [[#17 Rebuild or approximate a matrix]] |

> [!tip] What earns the explanation?
> **Compute:** leave the working. **Describe in general:** start with an $m\times n$ matrix, even if the example is $3\times2$. **Explain:** say what feature of this question made you choose the method. See Revision 00:01:49, 00:02:39 and 00:34:44.

---

# 02 Find the question · Data and statistics

Keep **Commonly Used Formulas.pdf** beside this guide. **F1** and **F2** below mean its first and second pages. The lecturer recommends a separate printout (Revision 01:27:01). The sheet gives the equations. Use the worked questions here to decide which numbers go in them.

| If the question says… | Turn to | Sheet |
|---|---|---|
| “State the type and level”, “time series or cross-sectional?” | [[#18 Classify the data]] | |
| “Choose a graph”, “construct a frequency distribution”, “misleading” | [[#19 Graphs and frequency tables]] | |
| “Which average makes sense?”, “growth”, “grouped data” | [[#20 Averages]] | F1 |
| “Compare variation”, “standardise”, “within two standard deviations” | [[#21 Spread and unusual values]] | F1 |
| “Sketch a box plot”, “percentile”, “fences”, “shape” | [[#22 Quartiles and box plots]] | F1 |
| “Or”, “and”, “neither”, “independent”, “odds” | [[#23 Probability rules]] | F1 |
| “Given that”, “draw a tree” | [[#24 Tables and trees]] | F1 |
| “Fill in the missing entries”, “are the events independent?” | [[#34 Complete a table and check your answers]] | F1 |
| “Of the defective parts, how many came from A?” | [[#25 Bayes and counting]] | F1 |
| “How many possible orders, groups or labels?” | [[#25 Bayes and counting]] | F1 |
| “Is this a CDF?”, “expected value”, “discrete uniform” | [[#26 Discrete distributions]] | F1 |
| “Exactly”, “at most”, “at least” with a fixed number of trials | [[#27 Binomial questions]] | F2 |
| “Uniform between”, “normal”, “top 1%”, “find the score” | [[#28 Continuous distributions]] | F2 |
| “Random sample”, “standard error”, “where will the mean fall?” | [[#29 Sampling and estimation]] | F2 |
| “Underfilled”, “target met”, “cost of an error”, “power” | [[#30 Hypotheses and errors]] | F2 |
| “Reject?”, “p-value”, “confidence interval”, “how many samples?” | [[#31 Test a mean]] | F2 |
| “Sort by correlation”, “is the relationship significant?” | [[#32 Correlation]] | F1, F2 |
| “Fit a line”, “which costs more?”, “explain R²” | [[#33 Regression]] | F2 |

**Source key.** LA = linear algebra. Logic = sessions 4.1–4.2. Numbers = Lecture 5. Stats = statistics recordings (2.1 onwards are named `Sec`). Revision = the evening sample-paper recording. **Practice** numbers refer to the numbered note and question in this folder. Each timestamp introduces the method that follows. Practice data are questions, not quotations from the lecturer.

---

# 03 Truth tables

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

---

# 04 Boolean laws and DNF

**Logic 4.2 · 00:29:55–00:33:27; Revision · 00:06:11–00:07:07**

**Disjunctive normal form (DNF)** means OR between groups, AND inside each group. A letter or its negation is a **literal**. One literal can be a group on its own.

- $\neg A\lor(B\land C)$ qualifies. The NOT touches just A.
- $A\to(B\land C)$ does not. For **Practice 12, Q5**, replace the implication with $\neg A\lor(B\land C)$ (Logic 4.1, 00:20:48). Stop there for ordinary DNF.
- $\neg(A\land B)$ does not qualify as written. The NOT covers a bracket.

**Full DNF from a truth table** (Logic 4.2, 00:31:56). Take only the true rows. In each row write a letter for 1 and its negation for 0. Join the letters with AND. Join the rows with OR. The single true row in §03 gives $X\land Y\land\neg Z$. Every variable appears.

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

Swap the order or regroup a run of the same operator (commutative and associative laws). Two NOTs cancel. To distribute, copy the outside letter into both groups:

$$A\land(B\lor C)=(A\land B)\lor(A\land C)$$
$$A\lor(B\land C)=(A\lor B)\land(A\lor C)$$

**Practice 12, Q4 · Logic 4.2, 00:14:29–00:18:43**

| Move | Expression |
|---|---|
| Given | $\neg(A\lor\neg B)\lor\neg(\neg A\lor B)$ |
| Push both NOTs inside. Flip each inner OR. | $(\neg A\land\neg\neg B)\lor(\neg\neg A\land\neg B)$ |
| Cancel double negatives | $(\neg A\land B)\lor(A\land\neg B)$ |

This says exactly one is true. It is already DNF. Writing XOR instead would lose that form.

**Consistent?** Logic 4.2, 00:19:34. Can all the statements hold in the same row? For $A\to B$ and $\neg B$ (Practice 12, Q8), $A=0,B=0$ works. One row is enough to prove consistency.

---

# 05 Binary arithmetic

**Numbers Part 1 · 00:02:26, 00:07:21–00:18:03**

A bit is one switch, 0 or 1. A word is a group of bits. A 1 means “take this column’s value”. The column just left of the point is worth **one**, because $2^0=1$. Each step left doubles the value. Each step right halves it.

**2025 question · Numbers Part 2, 00:13:46** · Read $1001.1001_2$.

| Place | 8 | 4 | 2 | 1 | Point | 1/2 | 1/4 | 1/8 | 1/16 |
|---|---|---|---|---|---|---|---|---|---|
| Bit | 1 | 0 | 0 | 1 | . | 1 | 0 | 0 | 1 |
| Take | 8 | 0 | 0 | 1 | . | 0.5 | 0 | 0 | 0.0625 |

**Answer:** $8+1+0.5+0.0625=9.5625$. The little 2 says which base to use. It does not multiply the answer.

**Going back to binary** (Numbers Part 1, 00:12:00–00:18:03; Practice 15, Q2). For 22, the largest place that fits is 16. That leaves 6. Skip 8, take 4, take 2, skip 1. In place order, `10110`. With $n$ unsigned bits you have $2^n$ patterns, starting at zero. Four bits can hold 0 to 15.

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

---

# 06 Signed numbers and fractions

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

---

# 07 IEEE 754

**Numbers Part 3 · 00:02:45–00:04:55** · Single precision uses 32 bits. For an ordinary number move the point until one 1 sits to its left. Count how many places you moved. That count, with its sign, is the exponent $e$.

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

Double $1/7$ to get $2/7$, then $4/7$, then $8/7$. Write 0, 0, 1. The remainder is $1/7$ again. So $0.001001\ldots_2=1.001001\ldots_2\times2^{-3}$. The first 23 fraction bits end in `100`. The discarded part starts `1001…`, so round up here.

```text
0 | 01111100 | 00100100100100100100101
```

> [!warning] The recordings disagree
> Revision 01:36:18 uses 128. Part 3, 00:04:08, and the 2026 question hint say **127**. The word above uses $127-3=124$. Do not store the leading 1 twice.

**Special fields** (Part 3, 00:07:49–00:11:34). Exponent all zeros: zero if the fraction is zero, otherwise a subnormal with no hidden 1. All ones: infinity if the fraction is zero, otherwise NaN. **Cancellation** (00:14:06): subtract nearly equal rounded values and the small difference can be dominated by the rounding errors.

---

# 08 Vectors and geometry

**LA 1.1 · 00:00:43–00:06:38; LA 1.2 · 00:00:36**

A vector is an ordered list. The entries could describe one object in a dataset. In a picture, $(6,4)$ can mean a point or the instruction “go 6 right and 4 up”. A **standard unit vector** moves one step along one axis. In two dimensions these are $(1,0)$ and $(0,1)$.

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

For non-zero vectors, a positive dot product means an angle below 90°, zero means 90° (**orthogonal**), negative means above 90°. A line perpendicular to a fixed arrow separates the two sides in the plane.

**Practice 02, Q6:** dot product 12, lengths 4 and 6. If the question wants the angle itself:

$$\cos\theta=\frac{a\cdot b}{\lVert a\rVert\lVert b\rVert}=\frac{12}{4\times6}=0.5,\qquad \theta=60^\circ.$$

> [!tip] Distance and angle answer different questions
> For distance, subtract first. For angle, dot the two original vectors. A unit vector has length 1. It need not point along an axis.

---

# 09 Matrices and vectors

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

---

# 10 Matrix products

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

## When several products appear together

**LA 3.1 · 00:15:35–00:17:39; Revision · 00:27:06**

You can regroup $(AB)C=A(BC)$, but you cannot swap the order. In $A(Bx)$, B acts on x first. Write the sizes before starting the arithmetic. A row times a column can give one number. A column times a row gives a whole matrix, as in §17.

**Practice 07, Q3.** The matrix with rows `(0,1)` and `(1,0)` swaps columns when it is on the right and rows when it is on the left.

```text
Original         Swap on right      Swap on left
[ 1  2 ]           [ 2  1 ]           [ 3  4 ]
[ 3  4 ]           [ 4  3 ]           [ 1  2 ]
```

---

# 11 Systems of equations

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

The new equation is $-5x_2=4$, so $x_2=-4/5$. In the first equation, $x_1+2(-4/5)=2$, giving **$x_1=18/5$, $x_2=-4/5$**.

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

In two variables, intersecting lines have one common point, separate parallel lines have none, and coincident lines have infinitely many. If the question names Gauss–Jordan, use §12 instead of stopping at a staircase.

---

# 12 Gauss–Jordan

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

---

# 13 Inverses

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

**For a 2 × 2 existence question** (LA 3.1, 00:26:05–00:27:28), label the rows $(a,b),(c,d)$. If $ad-cb=0$ there is no inverse. Practice 07, Q7: rows $(2,4),(1,2)$ give $2(2)-1(4)=0$.

---

# 14 Eigenvectors and eigenvalues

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

**LA 2.3 · 00:18:06.** For a triangular or diagonal matrix, read the eigenvalues off the diagonal. The practice matrix above is neither. The question supplies its eigenvalues.

---

# 15 Eigendecomposition and powers

**LA 3.2 · 00:07:32–00:09:26 · Practice paper, eigenvectors Task 2(b)**

An eigendecomposition writes $A=PDP^{-1}$. Every column of P needs a partner in the **same position** on the diagonal of D. P must be invertible.

**LA 2.3, 00:09:32** · Repeat §14 for each supplied value. Here are the two non-zero reduced equations in each case. Choose a non-zero last entry to give whole numbers.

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

**How the right block was found** (LA 3.1, 00:35:04). Start with $(P\mid I)$, as in §13. Each instruction uses the updated rows.

| Pivot | Make it 1 | Clear the rest of that column |
|---|---|---|
| First | Divide row 1 by −2 | Add row 1 to row 2. Subtract twice row 1 from row 3. |
| Second | Multiply row 2 by −2 | Subtract half row 2 from row 1 and one row 2 from row 3. |
| Third | Multiply row 3 by −1 | Subtract row 3 from row 1. |

## Compute A⁵ + 3A³

**LA 3.2 · 00:18:00–00:21:12; LA 3.1 · 00:15:35 · Practice Task 2(c)**

Neighbouring $P^{-1}P$ pairs cancel to I. Only D needs the power. Compute $P(D^5+3D^3)P^{-1}$ using §10. For each diagonal entry compute $d^5+3d^3$. For 2 this is $32+24=56$; for 4 it is 1216; for −4 it is −1216.

```text
    P times the new diagonal         then times P⁻¹
    [ −112  −1216   2432 ]         [ −1104  −2768  −2544 ]
    [  −56  −1216   1216 ]    →    [ −1160   −168  −1272 ]
    [  112   2432  −1216 ]         [  2320  −2096   1328 ]
```

**Spectral decomposition** (LA 3.2, 00:09:36–00:12:59). For real symmetric A, choose perpendicular unit eigenvectors. Then $P^TP=I$, so $A=PDP^T$. A transpose replaces the inverse **only** with that orthogonal P. The P above does not have unit columns.

---

# 16 Singular values and SVD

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

In the full SVD, U and V are orthogonal. Their columns are perpendicular unit vectors. $\Sigma$ is rectangular diagonal with non-negative singular values. Keep each column, value and row together if you reorder them.

**Task 3(b)** asks for the compact product. For this example the two pairs above give a $3\times2$ U, a $2\times2$ diagonal with 1 and $\sqrt{10}$, and $V^T=I_2$ in the given pair order. The recording discusses extra columns at 00:13:43 but does not give a separate worked compact algorithm.

**If given the Gram matrix** (LA 3.3, 00:05:22): the singular values are square roots of the eigenvalues of $A^TA$. Do not square them again.

---

# 17 Rebuild or approximate a matrix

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

---

# 18 Classify the data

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
- The **same CEO** each year: time series. The subject stays fixed and time advances at regular intervals.

If asked which average you can use, keep your level of measurement in sight and turn to §20.

---

# 19 Graphs and frequency tables

**Stats 1.2 · 00:01:37–00:06:45**

The lecture has 44 price-to-earnings ratios. Does the reader need to recover the original numbers, see clusters, or see a trend? That decides the graph.

| What do you need to see? | What to draw |
|---|---|
| Individual values in order | **Stem and leaf**. For 7 and 9 write `0 : 7 9`. Key: `1 : 3` means 13. Repeat leaves for repeats. |
| Ties in a short list | **Dot plot**. Four occurrences of 10 make four dots stacked over 10. |
| Shape of a numerical distribution | **Histogram**. Use adjoining intervals, with no double counting at a boundary. |

## Build the histogram from counts

**Stats 1.2 · 00:06:45–00:15:00 · The 44 ratios**

Put 10 in the **second** group, not both. The groups have equal width. Divide a count by 44 for its relative frequency. Keep a running total for “how many below…?”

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

**Stats 1.2 · 00:18:11–00:26:50.** Join group midpoint frequencies for a frequency polygon. Plot running totals at upper boundaries for an **ogive**. Use a line for changes over time, separate bars for categories, a pie for parts of a whole, and a scatterplot for paired numbers. On a log scale, equal steps represent equal factors.

> [!warning] “Why is this graph misleading?” · 00:27:03
> Read the first tick and the tick spacing. The lecture’s axis starts at 2.1. Cutting off the bottom can make a small difference look large. Explain what the reader would overestimate.

---

# 20 Averages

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
- **Only numerical bands and counts available:** multiply each midpoint by its frequency. Add these products and divide by the total frequency. This grouped mean is an estimate because the exact values are missing.
- **Midrange** uses only the two extremes: $(\min+\max)/2$. A **trimmed mean** removes the specified share from each end of the sorted list before averaging what remains.

---

# 21 Spread and unusual values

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

---

# 22 Quartiles and box plots

**Stats 1.3 · 00:25:00–00:28:20 · F1, IQR and Midhinge**

A percentile is a position in a sorted list. Quartiles mark the quarter, halfway and three-quarter positions. The space from $Q_1$ to $Q_3$ holds the middle half of the data.

## Work from the raw list

**Practice 21, Q9 · Stats 1.3, 00:27:27 and 00:28:20–00:31:44**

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

**Describe the picture:** the lower half of the box spans $77-61=16$, the upper half just $85-77=8$. The lower whisker is longer too. These scores stretch further towards low values, so the sketch suggests **left skew**. Name the tail, not the side holding the median.

**Another percentile?** Stats 1.3, 00:25:43; Practice 21, Q10. For 73 sorted values the lecture places the 95th percentile at $0.95(73)=69.35$. Go 35% of the way from observation 69 to 70. With 40 and 44 that gives $40+0.35(44-40)=41.4$.

---

# 23 Probability rules

**Stats 2.1 · 00:00:30–00:07:14, 00:07:29–00:16:53 · F1, Probability**

Roll a die. The **experiment** is one roll, the **sample space** is the list of possible outcomes $\{1,2,3,4,5,6\}$, and an **event** is a set of outcomes. The chance of an impossible event is 0. The whole space has probability 1.

| Where does the probability come from? | Approach |
|---|---|
| Observed share across repeated trials | Empirical. Over many trials the relative frequency settles towards the probability (law of large numbers). |
| Counting equally likely outcomes | Classical. Divide favourable outcomes by total outcomes. |
| An informed judgement | Subjective. Say whose judgement it is. |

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

- **Mutually exclusive:** cannot happen together. The overlap is zero. **Collectively exhaustive:** together they cover every possibility. Red and black in this pack do both.
- **Independent:** learning B leaves the chance of A unchanged. In the table $P(\text{queen}\mid\text{red})=2/26=4/52$. A queen and red can coincide, yet they are independent.
- For **AND** in general, multiply $P(B)$ by $P(A\mid B)$. Only replace the second factor with $P(A)$ when independence is justified.

**Odds** (00:15:29). Four to one **against** means four losing parts to one winning part. Chance of winning: $1/(4+1)=0.2$.

**Backup systems** (00:20:09). With independent failure chances of 0.03, both computers fail with probability $0.03^2=0.0009$. A shared cause of failure would call independence into question.

---

# 24 Tables and trees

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

**Stats 2.3 · 00:02:32 and 00:05:58; Stats 2.2 · 00:13:12 · Worked question in §34**

The executive row has 37 people. If the high count is hidden, the other cells leave $37-6-16=15$. A conditional share applies to the **condition’s total**. “Half of the hardbacks are youth books” means half the hardback column, not half of all books.

The recording explains totals and denominators. It does not walk through the entire past-paper puzzle with several missing entries. If a total only fixes the sum of two blanks, it does not yet fix either individual count.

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

---

# 25 Bayes and counting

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

**Sample 3(d) · Same rule with probabilities.** Machine A makes half the parts. Of its parts, 6% are defective. Overall 4% are defective. Let D mean defective.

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

---

# 26 Discrete distributions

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
> Trace it from left to right. It starts at 0 below all possible values, never falls, stays between 0 and 1, and reaches 1 here. Flat gaps are fine. A downward step would mean adding a negative probability. Do **not** add the CDF column to check for 1.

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

---

# 27 Binomial questions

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

---

# 28 Continuous distributions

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

**F2, first small table:** the middle 90% leaves 10% outside, split into 5% per tail. At $z=1.645$ the right tail is 0.05. For the top 1% use the row with right tail 0.01, giving $z=2.326$. To recover an original score use $x=\mu+z\sigma$ (00:18:46 and 00:21:37).

**2024 question:** mean zero and $P(X>0.1)=0.05$. The matching left tail is also 0.05, so $P(-0.1<X<0.1)=0.90$. If the mean were elsewhere, opposite endpoints around zero would not guarantee equal tails.

**John’s score** (00:19:47–00:20:31). $z=(86-75)/7\approx1.57$. The lecture’s full table gives 0.4418 between 0 and 1.57. Add the left half: $0.5+0.4418=0.9418$. About 94% scored below him. **F2 does not list 1.57**. Its short table is not the full table used here.

---

# 29 Sampling and estimation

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

For one reading use $\sigma$. For a mean of $n$ independent readings use its **standard error** $\sigma/\sqrt n$. Four times as many observations halve that spread. Standard error describes repeated means, not the error in one particular sample.

The **central limit theorem** explains why a mean can look roughly normal even when individual values do not. The lecture uses 30 as a rule of thumb, not a guarantee. For the normal population in the sample question, you can work with a mean of 16.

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
> Here the population mean **27** is given. The means of different samples move around it. In §31 you have a sample mean and ask which population targets are compatible with it. The centre of the interval changes.

---

# 30 Hypotheses and errors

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

$\alpha$ is the chance of a Type I error when the null holds. $\beta$ is the chance of a Type II error at the alternative considered. **Power** is $1-\beta$, the chance of detecting that departure. At fixed sample size, making false alarms rarer can increase missed faults. Compare the actual consequences if asked which costs more.

**Sample 4(c) · Revision 02:09:11–02:10:13.** Across 1,000 tests with true nulls at $\alpha=0.05$, expect $1000(0.05)=50$ false alarms. That is an expectation, not a promise of exactly 50.

---

# 31 Test a mean

**Stats 4.2 · 00:00:04–00:06:19 · F2, Test Statistics**

The paper cutter should cut sheets 216 mm wide. The **known population** standard deviation is 0.023 mm. A random sample of 50 averages 216.007 mm. Is the mean width **above** target at the 5% level?

## Critical-value method

| Step | Working |
|---|---|
| Claim | $H_0:\mu\le216$, $H_1:\mu>216$. Right tail. |
| Decision rule | At $\alpha=0.05$, reject for $z>1.645$ (F2). |
| Gap | $216.007-216=0.007$ mm |
| Standard error | $0.023/\sqrt{50}=0.00325269\ldots$ mm |
| How many standard errors? | $z=0.007/(0.023/\sqrt{50})=2.152$ |
| Decision | $2.152>1.645$. Reject $H_0$. There is evidence the machine cuts too wide on average. |

A small physical gap can still be large compared with the variation in sample means. Keep the unrounded standard error in your calculator.

## If the question says “different” instead

**Stats 4.2 · 00:06:19–00:07:53**

Now $H_0:\mu=216$ and $H_1:\mu\ne216$. The z-score stays 2.152. The cut-offs move to −1.96 and 1.96. Reject: there is evidence that mean width differs from 216 mm.

**Use the route the question names.** These are alternatives for that two-tailed question, not extra steps to do every time.

- **p-value** (00:08:12–00:10:29). Under the null, how often would a result be at least this far out in either direction? Double the upper-tail area here. The recording gives about 0.031, below 0.05. Reject. F2 does not tabulate that exact area.
- **95% confidence interval** (00:10:36–00:11:14). Centre it on the **sample mean**: $216.007\pm1.96(0.023/\sqrt{50})$. This gives about 216.0006 to 216.0134 mm. The target 216 is outside. Rounding to two decimals too early hides that difference.

> [!warning] “How many samples are needed to reject?” · 2025 and 2026 questions
> Here $n$ is missing. F2 gives the test statistic for a **known** sample size. I found no worked method for solving for $n$ in the recordings. The recording skips this. Do not mistake the “four times as many” rule in §29 for a solution to this question.

**Stats 4.1, 00:08:24.** When a result is inside the cut-offs, write “fail to reject” and say what the data did not establish. You have not proved the null.

---

# 32 Correlation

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

---

# 33 Regression

**Stats 4.3 · 00:10:26–00:15:15 · F2, Regression**

A fitted line predicts y from x. In $\hat y=b_0+b_1x$, the hat means **predicted**. The intercept $b_0$ is the prediction at zero. The slope $b_1$ is the change in predicted y for **one extra unit of x**.

![[afods-line.svg|385]]

**Sample 4(d) · Revision 02:11:11–02:14:36.** The processor model gives watts as $15.73+0.032x$ for speed x in MHz. Each extra MHz adds 0.032 watts to the prediction. At 3000 MHz, $15.73+0.032(3000)=111.73$ watts. The intercept is 15.73 watts at 0 MHz. Zero is outside the observed range and does not describe a working processor.

For two price lines, the higher **slope** means a higher charge per unit. To compare the actual bills, put the **same requested usage** into each line. A higher starting charge can change which is cheaper. A prediction far outside the observed range is extrapolation.

## Fit the line from data

**Stats 4.3 · 00:16:15–00:23:15 · Practice 33, Q5**

For $x=1,2,3,4,5$ and $y=2,4,5,4,5$, the means are 3 and 4. Use the same differences as §32. The lecturer explains the formulas; the arithmetic below uses the practice question.

| x | y | $x-3$ | $y-4$ | Product | Squared x gap |
|---|---|---|---|---|---|
| 1 | 2 | −2 | −2 | 4 | 4 |
| 2 | 4 | −1 | 0 | 0 | 1 |
| 3 | 5 | 0 | 1 | 0 | 0 |
| 4 | 4 | 1 | 0 | 0 | 1 |
| 5 | 5 | 2 | 1 | 2 | 4 |
| Sum | | | | **6** | **10** |

Slope $b_1=SS_{xy}/SS_{xx}=6/10=0.6$. Intercept $b_0=4-0.6(3)=2.2$. The fitted line is **$\hat y=2.2+0.6x$**. At $x=6$ it gives 5.8, just outside the observed x range.

## How good is the fit?

**Stats 4.3 · 00:19:44–00:21:12, 00:24:57–00:29:49 · Practice 33, Q9**

A **residual** is observed minus predicted. At $x=1$ it is $2-2.8=-0.8$. The fitted line minimises the sum of squared residuals (SSE). If the total variation SST is 6 and SSE is 2.4, the explained part is $6-2.4=3.6$. Then $R^2=1-2.4/6=0.60$. **The line explains 60% of the variation in y.** That is not a percentage of correct predictions.

---

# 34 Complete a table and check your answers

**Practice 25, Q11–12 · Stats 2.3, 00:00:06–00:03:38 · F1**

A café has 100 customers. Of the 60 who come in the morning, 45 buy coffee. Another 15 buy coffee in the afternoon. Find the chance of buying coffee, the chance of buying coffee **given afternoon**, and whether coffee and morning are independent.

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

**Stats 2.2 · 00:17:14.** Among morning visitors $45/60=0.75$ buy coffee. That differs from 0.60 overall. **The events are not independent.** The two numbers and their comparison are the explanation.

## Before handing in

**Revision · 00:02:39, 00:16:04, 00:34:44, 02:16:17.** Can the marker see your working and which part it answers? Check the original signs, the requested output and the units. A general description needs more than the numbers in the example.

> [!note] Limits of the recordings
> I found no worked method for minimising the number of gates in a Boolean circuit, calculating IEEE relative error (2024 questions), or solving the rejection question for sample size (§31). The two small tables on F2 also do not replace the full z and t tables used in §§28 and 32.
