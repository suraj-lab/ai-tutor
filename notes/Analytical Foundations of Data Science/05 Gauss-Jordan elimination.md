---
topic: Analytical Foundations of Data Science (BUCI091H7), Linear algebra 2.2, Gauss-Jordan elimination
lecture: "~/Projects/ai-tutor/lectures/BUCI091H7/22-gaussjordan_default.txt"
---
# Gauss-Jordan elimination

**The question:** how do you do the elimination from [[04 Systems of linear equations]] without writing every variable every time?
**The answer:** write the system as an **augmented matrix** and apply three **row operations** until it is in **reduced row echelon form**. Then you can read the solution off.

> [!tip] The one idea
> It is the **same algorithm** as last time, with shorter notation:
> - Equations become **rows**. Variables become **columns** (never written).
> - For each **pivot**: make it a **1**, then make **everything above and below it zero**.
> - Finish when every pivot is 1 and sits alone in its column: then the right-hand side *is* the answer.

*Timestamps are `hh:mm:ss`. Builds on [[03 Matrices]] and [[04 Systems of linear equations]]. Examples were checked in Python.*

---

## Part 1 — Why a new notation? (00:00:49–00:04:18)

"This is too much to write" (00:00:49). The variables are important, but you don't need to write them: what matters are the **coefficients** and the **right-hand sides** (00:01:08–00:01:25).

A system of $m$ equations in $n$ variables has three parts (00:01:33–00:02:02):
- an $m \times n$ **coefficient matrix** $A$,
- a vector of $n$ **variables** $\mathbf{x}$,
- a vector of $m$ **constants** $\mathbf{b}$.

As with one equation and the dot product ([[04 Systems of linear equations]]), the whole system becomes a **matrix-vector product** ([[03 Matrices]]):

$$A\mathbf{x} = \mathbf{b}$$

### Augmented matrix (00:03:00–00:04:18)
Still too much to write, since $\mathbf{x}$ and the equals sign never change. So write the coefficient matrix, a **divider line**, then $\mathbf{b}$:

$$\left(\begin{array}{ccc|c} 1 & 2 & 0 & 3 \\ 4 & -1 & 1 & 2 \end{array}\right)$$

"Every coefficient here is multiplied by $x_1$, every coefficient here is multiplied by $x_2$, and here times $x_n$." The divider "ensures that we don't forget that this is the right-hand side, which is not connected to these variables". It's called an **augmented matrix**, used only for this purpose.

---

## Part 2 — Row echelon form (00:04:18–00:08:40)

The **triangular form** of [[04 Systems of linear equations]] becomes **row echelon form** in matrix notation (00:04:24–00:04:42). "Echelon" is a formation of ships or troops staggered along a diagonal.

A matrix is in **row echelon form** if the **first non-zero entries of the rows** (the **pivots**) form a **staircase** (00:04:42–00:05:58):
- Moving **down** the rows, the pivots move to the **right** and never to the left.
- "It doesn't have to be an even staircase": steps can be long.
- **Everything to the left of a pivot** is zero.
- **Everything below a pivot** (the whole column below) is zero.
- What's **above** a pivot can be anything.
- Rows of **all zeros** may appear, but only at the **bottom**.

It also exists for ordinary matrices, without the divider (00:06:04–00:06:23).

### Spot the pivots (00:06:23–00:08:40)
Mark the pivots, then check the conditions. Six patterns, with my own numbers (the lecture's matrices are on slides I don't have):

| | Matrix | Row echelon form? | Why |
|---|---|---|---|
| A | $\begin{pmatrix}1&2&3\\0&1&4\\0&0&5\end{pmatrix}$ | **yes** | pivots step right; zeros below them |
| B | $\begin{pmatrix}1&2&3\\0&4&5\\0&6&7\end{pmatrix}$ | no | the pivot 4 has a non-zero entry (6) **below** it |
| C | $\begin{pmatrix}0&0&1\\0&2&3\\4&5&6\end{pmatrix}$ | no | the staircase goes the wrong way (non-zeros below the first pivot) |
| D | $\begin{pmatrix}2&1&0\\0&0&3\\0&0&0\end{pmatrix}$ | **yes** | a long step is fine, and the zero row is at the bottom |
| E | $\begin{pmatrix}0&0&0\\0&1&2\\0&0&3\end{pmatrix}$ | no | a zero row **above** non-zero rows |
| F | $\begin{pmatrix}1&0&5\\0&0&2\\0&0&0\end{pmatrix}$ | **yes** | pivots in columns 1 and 3; zero row at the bottom |

"As soon as you have a pivot you have to do a step" (00:07:07). Moving the zero row to the bottom would fix E. The lecturer makes the same point about a similar matrix (00:07:52–00:08:12).

---

## Part 3 — Reduced row echelon form (00:08:40–00:09:24)

It must be in row echelon form **and**:
1. **Every pivot is 1.**
2. The **whole pivot column** is zero **except for the pivot**: zeros **above** as well as below.

$$\left(\begin{array}{ccc|c} 1 & 0 & 0 & * \\ 0 & 1 & 0 & * \\ 0 & 0 & 1 & * \end{array}\right)$$

"This seems a bit arbitrary, but we'll see why this is a very nice thing to have."

---

## Part 4 — Why row echelon form is useful (00:09:24–00:10:13)

Translate a row echelon augmented matrix back into equations and you get the triangular form, so you can **back-substitute**. "If the augmented matrix is in row echelon form, the system of linear equations that it corresponds to is in triangular form and we can use back substitution" (00:10:01–00:10:13).

---

## Part 5 — The three row operations (00:10:13–00:11:26)

The three operations from [[04 Systems of linear equations]], phrased for rows:

| Row operation | Notation | Same as |
|---|---|---|
| **Interchange** two rows | $R_i \leftrightarrow R_j$ | swap two equations |
| **Multiply** a row by a **non-zero** number | $R_i \leftarrow c\,R_i$ | multiply an equation |
| **Add a multiple** of one row to another | $R_i \leftarrow R_i + c\,R_j$ | add a multiple of an equation |

Each gives an augmented matrix for an **equivalent** system (same solutions) (00:10:48–00:11:16).

---

## Part 6 — The algorithm (00:11:16–00:12:33)

1. Write the system as an **augmented matrix**.
2. Look at the next pivot position. If the entry is **zero**, find a row below with a non-zero entry in that column and **swap** it up. (This is "a slight technical condition".)
3. **Divide** the pivot row by the pivot value, so the pivot becomes **1**.
4. Use the pivot row to make **every other entry in the pivot column zero** (**below and above**).
5. **Repeat** for the next pivot.
6. **Clean up**: move any all-zero rows to the bottom.

Result: reduced row echelon form.

---

## Part 7 — A worked example (00:12:33–00:17:34)

A system of three equations (the coefficients below are reconstructed from the lecture's arithmetic, since the transcript garbles the first row):

$$\left(\begin{array}{ccc|c} 1 & -6 & -4 & -5 \\ 2 & -10 & -9 & -4 \\ -1 & 6 & 5 & 3 \end{array}\right)$$

**Pivot 1** (column 1). The top-left entry is already 1, so no swap or division. Clear the column below (00:13:26–00:14:41):
- $R_2 \leftarrow R_2 - 2R_1$: $\ (2, -10, -9 \mid -4) - 2(1, -6, -4 \mid -5) = (0, 2, -1 \mid 6)$.
- $R_3 \leftarrow R_3 + R_1$: $\ (-1, 6, 5 \mid 3) + (1, -6, -4 \mid -5) = (0, 0, 1 \mid -2)$. "It also eliminates the second entry by chance."

$$\left(\begin{array}{ccc|c} 1 & -6 & -4 & -5 \\ 0 & 2 & -1 & 6 \\ 0 & 0 & 1 & -2 \end{array}\right)$$

**Pivot 2** (column 2, the entry 2). Make it 1, then clear above and below (00:14:41–00:16:11):
- $R_2 \leftarrow \tfrac12 R_2$: $\ (0, 1, -\tfrac12 \mid 3)$.
- $R_1 \leftarrow R_1 + 6R_2$: $\ (1, 0, -7 \mid 13)$. The row below already has 0 there.

$$\left(\begin{array}{ccc|c} 1 & 0 & -7 & 13 \\ 0 & 1 & -\tfrac12 & 3 \\ 0 & 0 & 1 & -2 \end{array}\right)$$

**Pivot 3** (column 3). Already 1. Clear above it (00:16:11–00:16:51):
- $R_1 \leftarrow R_1 + 7R_3$: $\ (1, 0, 0 \mid -1)$.
- $R_2 \leftarrow R_2 + \tfrac12 R_3$: $\ (0, 1, 0 \mid 2)$.

$$\left(\begin{array}{ccc|c} 1 & 0 & 0 & -1 \\ 0 & 1 & 0 & 2 \\ 0 & 0 & 1 & -2 \end{array}\right)$$

Reduced row echelon form. "Because there's just a single one here and zeros elsewhere, we get that $x_1$ is already exactly the value that we have here." So:

$$x_1 = -1,\quad x_2 = 2,\quad x_3 = -2$$

Check in the original: $-1 - 12 + 8 = -5$ ✓, $-2 - 20 + 18 = -4$ ✓, $1 + 12 - 10 = 3$ ✓.

> [!tip] If you forget how to read it (00:18:04–00:18:12)
> "You can just always translate back to the system of linear equations." Column 1 is $x_1$, column 2 is $x_2$, and so on.

---

## Part 8 — Reading the three cases from the reduced form (00:17:42–00:21:11)

| What the reduced form looks like | Meaning |
|---|---|
| **Only diagonal 1s**, zeros elsewhere | **unique solution**: read it off the right-hand side, e.g. $x_1 = 5,\ x_2 = 3,\ x_3 = -1,\ x_4 = 7$ |
| an **all-zero row with a non-zero right-hand side** | **no solution** (a contradiction, like $0 = 5$) |
| **all-zero rows** and their right-hand sides are **zero**, with variables left over | **infinitely many solutions** |

All-zero rows already show there's not going to be a unique solution (00:18:42–00:18:54). "An all zero row with a zero on the right-hand side is not a problem. That's just a true statement" (00:19:19–00:19:26).

### Writing the infinite case (00:19:32–00:21:01)
Example: reduced form with two all-zero rows (my reconstruction of the lecture's slide, giving its stated answer):

$$\left(\begin{array}{cccc|c} 1 & 0 & 1 & 1 & 7 \\ 0 & 1 & 1 & 0 & 0 \\ 0 & 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 & 0 \end{array}\right)$$

Go back to equations: $x_1 + x_3 + x_4 = 7$ and $x_2 + x_3 = 0$.
- The variables at the **pivots** ($x_1$, $x_2$) are the **dependent** ones.
- All other variables ($x_3$, $x_4$) become **free**: move them to the right-hand side.
- Rename them $x_3 = s$, $x_4 = t$ (00:20:00–00:20:36).

$$x_1 = 7 - s - t,\quad x_2 = -s,\quad x_3 = s,\quad x_4 = t \qquad s, t \in \mathbb{R}$$

"For any value that we choose for these two values we can compute a solution for this system."

---

## Part 9 — Bonus (optional): two solutions mean infinitely many (00:21:24–00:25:43)

The lecturer says this is "optional content ... not something that you need to know". The claim: **every system has no solution, one solution, or infinitely many.**

**Setup.** Write the system as $A\mathbf{x} = \mathbf{b}$. It's enough to show: **if there are two different solutions, there are infinitely many** (00:22:06–00:22:48).

**Proof (00:22:48–00:25:43).** Let $\mathbf{s}_1 \ne \mathbf{s}_2$ both be solutions: $A\mathbf{s}_1 = \mathbf{b}$ and $A\mathbf{s}_2 = \mathbf{b}$. Pick **any** numbers $c, d$ with $c + d = 1$ (negatives allowed). Claim: $c\,\mathbf{s}_1 + d\,\mathbf{s}_2$ is also a solution.

$$\begin{aligned} A(c\,\mathbf{s}_1 + d\,\mathbf{s}_2) &= A(c\,\mathbf{s}_1) + A(d\,\mathbf{s}_2) && \text{matrix-vector product distributes over addition} \\ &= c\,(A\mathbf{s}_1) + d\,(A\mathbf{s}_2) && \text{scalars commute with the product} \\ &= c\,\mathbf{b} + d\,\mathbf{b} && \text{both are solutions} \\ &= (c + d)\,\mathbf{b} = \mathbf{b} && c + d = 1 \end{aligned}$$

There are infinitely many pairs $(c, d)$ with $c + d = 1$, so there are infinitely many solutions.

Example (mine): for $x_1 + x_2 = 2$, $\mathbf{s}_1 = (1, 1)$ and $\mathbf{s}_2 = (3, -1)$ are solutions. With $c = \tfrac72$, $d = -\tfrac52$ you get $(-4, 6)$, and $-4 + 6 = 2$ ✓.

---

> [!warning] Common slips
> - Writing the divider line but forgetting the right-hand side in a row operation: apply every operation to the **whole row**, including the number after the divider.
> - Only clearing **below** a pivot. Gauss-Jordan clears **above and below**.
> - Forgetting to make the pivot **1** before clearing.
> - Multiplying a row by $0$ (must be non-zero).
> - Treating a zero row with right-hand side $0$ as a contradiction: it's fine. A zero row with a **non-zero** right-hand side is the contradiction.
> - Arithmetic slips with negatives. The lecturer also makes them: "use a calculator".
> - Not moving **free** variables to the right-hand side when writing the solution set.

---

## Practice

**1.** Write $x + 2y = 3$, $4x - y = 2$ as an augmented matrix, then reduce it.
> [!success]- Answer
> $\left(\begin{array}{cc|c}1&2&3\\4&-1&2\end{array}\right)$. Reduced form: $\left(\begin{array}{cc|c}1&0&\tfrac79\\0&1&\tfrac{10}{9}\end{array}\right)$, so $x = \tfrac79$, $y = \tfrac{10}{9}$. (First step: $R_2 \leftarrow R_2 - 4R_1 = (0, -9 \mid -10)$.)

**2.** Which of the matrices A–F in Part 2 are in row echelon form, and what rule do B, C and E break?
> [!success]- Answer
> A, D and F are. **B**: a non-zero entry below a pivot. **C**: the pivots step the wrong way (left). **E**: a zero row above non-zero rows.

**3.** What two extra conditions turn row echelon form into **reduced** row echelon form?
> [!success]- Answer
> Every pivot is 1, and each pivot column is zero everywhere else (above the pivot too).

**4.** Is $\left(\begin{array}{cc|c}1&2&3\\0&1&4\end{array}\right)$ in reduced row echelon form? Is $\left(\begin{array}{ccc|c}1&2&0&1\\0&2&1&3\end{array}\right)$?
> [!success]- Answer
> The first is in row echelon form but **not reduced**: there's a 2 above the second pivot. The second is not reduced either: the second pivot is 2, not 1, and there's a 2 above it. (Its reduced form is $\left(\begin{array}{ccc|c}1&0&-1&-2\\0&1&\tfrac12&\tfrac32\end{array}\right)$.)

**5.** Read the solution: $\left(\begin{array}{ccc|c}1&0&0&5\\0&1&0&3\\0&0&1&-1\end{array}\right)$.
> [!success]- Answer
> $x_1 = 5$, $x_2 = 3$, $x_3 = -1$: a unique solution.

**6.** Read the solutions: $\left(\begin{array}{ccc|c}1&0&2&3\\0&1&-1&4\\0&0&0&0\end{array}\right)$.
> [!success]- Answer
> Infinitely many. The pivots are in columns 1 and 2, so $x_3$ is free: $x_3 = t$, $x_2 = 4 + t$, $x_1 = 3 - 2t$.

**7.** What does $\left(\begin{array}{cc|c}1&0&2\\0&1&3\\0&0&5\end{array}\right)$ say?
> [!success]- Answer
> The last row is $0 = 5$: a contradiction, so **no solution**.

**8.** Solve $x + y = 9$, $x - y = 1$ with Gauss-Jordan.
> [!success]- Answer
> $\left(\begin{array}{cc|c}1&1&9\\1&-1&1\end{array}\right)$. $R_2 \leftarrow R_2 - R_1$: $(0, -2 \mid -8)$. $R_2 \leftarrow -\tfrac12 R_2$: $(0, 1 \mid 4)$. $R_1 \leftarrow R_1 - R_2$: $(1, 0 \mid 5)$. So $x = 5$, $y = 4$.

**9.** What does $R_2 \leftarrow R_2 - 2R_1$ do, and is it allowed?
> [!success]- Answer
> It replaces row 2 with row 2 minus twice row 1 (the whole row, including the right-hand side). It's the "add a multiple of one row to another" operation, so it's allowed and gives an equivalent system.

**10.** Prove (briefly) that if $\mathbf{s}_1$ and $\mathbf{s}_2$ solve $A\mathbf{x} = \mathbf{b}$, so does $c\,\mathbf{s}_1 + d\,\mathbf{s}_2$ whenever $c + d = 1$.
> [!success]- Answer
> $A(c\,\mathbf{s}_1 + d\,\mathbf{s}_2) = c\,A\mathbf{s}_1 + d\,A\mathbf{s}_2 = c\,\mathbf{b} + d\,\mathbf{b} = (c + d)\,\mathbf{b} = \mathbf{b}$. It uses: the product distributes over vector addition, scalars commute with it, and $c + d = 1$.

---

## Next
- [[06 Eigenvectors and eigenvalues]]: using Gauss-Jordan to find special directions of a matrix.
