---
topic: Analytical Foundations of Data Science (BUCI091H7), Linear algebra 3.1, matrix multiplication and inverses
lecture: "~/Projects/ai-tutor/lectures/BUCI091H7/31-matrixmult_default.txt"
---
# Matrix multiplication and inverses

**The question:** can two matrix-vector products be replaced by one product with a single matrix? And can we "undo" a matrix?
**The answer:** yes. The **matrix product** $AB$ is built from dot products of rows of $A$ with columns of $B$, and it does the work of "apply $B$, then $A$" in one step. An **inverse** $A^{-1}$ undoes $A$ ($A^{-1}A = I$). It exists only for some square matrices, and you find it by running Gauss-Jordan on $(A \mid I)$.

> [!tip] The one idea
> - $(AB)_{ij}$ = **row $i$ of $A$** · **column $j$ of $B$**. The inner dimensions must match: $(m \times n)(n \times p) \to m \times p$.
> - It is **not commutative**: $AB \ne BA$ in general.
> - $A^{-1}$ undoes $A$. It lets you solve $A\mathbf{x} = \mathbf{y}$ by $\mathbf{x} = A^{-1}\mathbf{y}$.
> - To invert, reduce $(A \mid I)$ with Gauss-Jordan ([[05 Gauss-Jordan elimination]]). If the left side becomes $I$, the right side is $A^{-1}$.

*Timestamps are `hh:mm:ss`. Builds on [[03 Matrices]] (matrix times vector, identity), [[01 Vectors]] (dot product) and [[05 Gauss-Jordan elimination]]. Numbers were checked in Python. Slides were read from video frames.*

**Lecture goals (00:00:29–00:00:44):** compute a product of two matrices; understand the inverse and what it's for; use a modified Gauss-Jordan to compute an inverse.

---

## Part 1 — Motivation: two products or one? (00:00:44–00:02:53)

Take $\mathbf{a} = (2, 3)$, a rotation-type matrix $R$ and a flip $F$ (slide 4):

$$R = \begin{pmatrix}0&-1\\1&0\end{pmatrix}, \quad F = \begin{pmatrix}1&0\\0&-1\end{pmatrix}, \quad \mathbf{a}' = R\mathbf{a}, \quad \mathbf{a}'' = F(R\mathbf{a})$$

That is **two** matrix-vector products. "Could we do this in a different way where we multiply the two matrices and then multiply the vector?" (00:01:20–00:01:36).

**Why bother:** if you apply the same pair of operations to many vectors, one combined matrix is cheaper. Graphics programs store move/rotate/scale operations as **transformation matrices**, and it's nicer to keep a single matrix than "a long history of matrices" (00:01:36–00:02:23).

The question the lecture sets up (00:02:23): is there a matrix $M$ with $\mathbf{a}'' = M\mathbf{a}$? The answer is yes, and it's the matrix product.

```python
import numpy as np
a = np.array([2, 3]); R = np.array([[0, -1], [1, 0]]); F = np.array([[1, 0], [0, -1]])
print(R @ a, F @ (R @ a))   # [-3  2] [-3 -2]
print((F @ R) @ a)          # [-3 -2]   same answer, one matrix
```

> [!note] Not from the lecture: which order?
> The lecture poses the question and then defines the product. Using that definition, the combined matrix is $M = FR$ ($R$ is applied first, so it sits **next to the vector**). Check: $FR = \begin{pmatrix}0&-1\\-1&0\end{pmatrix}$ and $FR\,\mathbf{a} = (-3, -2)$ ✓. The other order, $RF$, gives $(3, 2)$, which is different.

---

## Part 2 — Notation: transpose, row and column vectors (00:03:09–00:06:19)

### Transpose (00:03:09–00:05:08)
$A^T$ ("$A$ transpose") swaps rows and columns: "the first column becomes the first row and the first row becomes the first column" (00:03:35).
- An $m \times n$ matrix becomes $n \times m$.
- Entry $a_{ij}$ of $A$ becomes entry $a_{ji}$ of $A^T$ (00:03:54).
- Do it twice and you get the original back: $(A^T)^T = A$ (00:04:47).

$$B = \begin{pmatrix}1&2&3\\4&5&6\end{pmatrix} \ (2 \times 3) \qquad B^T = \begin{pmatrix}1&4\\2&5\\3&6\end{pmatrix} \ (3 \times 2)$$

> [!note] Not from the lecture: the slide's example
> The lecture shows a $4 \times 3$ matrix $B$ and its $3 \times 4$ transpose. The numbers above are mine.

### Column vectors and row vectors (00:05:08–00:06:19)
- **Column vectors** of $A$: its columns, each an $m$-dimensional vector (as in [[03 Matrices]]).
- **Row vectors**: its rows. Best treated as a **$1 \times n$ matrix** (00:05:50). Multiply a $1 \times n$ matrix by an $n$-dimensional vector and you get the dot product (00:05:59–00:06:04).

---

## Part 3 — The definition (00:06:19–00:12:05)

Let $A$ be $m \times n$ and $B$ be $n \times p$.

> [!tip] Definition (00:06:44–00:08:32)
> $AB = C$ is an **$m \times p$** matrix. Entry $c_{ij}$ is the dot product of the **$i$-th row of $A$** (a $1 \times n$ matrix) and the **$j$-th column of $B$** (an $n$-dimensional vector):
> $$c_{ij} = a_{i1}b_{1j} + a_{i2}b_{2j} + \dots + a_{in}b_{nj}$$

**Condition (00:06:47–00:07:10):** the number of **columns of $A$** must equal the number of **rows of $B$**. "Otherwise this is not well defined."

### The pen-and-paper layout (00:08:38–00:12:05)
Draw $A$ on the left, $B$ **above and to the right**, and the answer $C$ in the gap between them. "You should do this with pen and paper. I highly recommend that you do that" (00:08:42–00:08:55).

```
              | B (n x p) |
      ┌───────┼───────────┤
      │ A     │   C       │
      │(m x n)│ (m x p)   │
      └───────┴───────────┘
```

- $C$ "inherits the height of $A$" ($m$ rows) and "the width of $B$" ($p$ columns) (00:09:14–00:09:35).
- "I can never remember how the matrix product works. I always have to write it out like that" (00:09:41). The layout gives you the size of $C$ for free.
- To fill $c_{11}$: first row of $A$ with first column of $B$. For $c_{12}$: first row of $A$ with second column of $B$. Walk across the row, then go down one row of $A$ (00:09:55–00:12:02).

---

## Part 4 — The lecture's worked example (00:12:12–00:15:31)

$A$ is $3 \times 4$, $B$ is $4 \times 3$, so $C = AB$ is $3 \times 3$ (slide 10, read from the video frame):

$$A = \begin{pmatrix}-2&0&1&0\\1&3&-2&5\\2&4&0&-1\end{pmatrix}, \quad B = \begin{pmatrix}1&2&7\\0&1&-3\\4&-2&1\\0&0&1\end{pmatrix}$$

| Entry | Row of $A$ · column of $B$ | Value | Time |
|---|---|---|---|
| $c_{11}$ | $(-2)(1) + 0 + (1)(4) + 0$ | $2$ | 00:12:45 |
| $c_{12}$ | $(-2)(2) + 0 + (1)(-2) + 0$ | $-6$ | 00:13:01 |
| $c_{13}$ | $(-2)(7) + 0 + (1)(1) + 0$ | $-13$ | 00:13:22 |
| $c_{21}$ | $(1)(1) + 0 + (-2)(4) + 0$ | $-7$ | 00:13:42 |
| $c_{22}$ | $(1)(2) + (3)(1) + (-2)(-2) + 0$ | $9$ | 00:14:01 |
| $c_{23}$ | $(1)(7) + (3)(-3) + (-2)(1) + (5)(1)$ | $1$ | 00:14:18 |
| $c_{31}$ | $(2)(1) + 0 + 0 + 0$ | $2$ | 00:14:44 |
| $c_{32}$ | $(2)(2) + (4)(1) + 0 + 0$ | $8$ | 00:14:51 |
| $c_{33}$ | $(2)(7) + (4)(-3) + 0 + (-1)(1)$ | $1$ | 00:15:04 |

$$C = \begin{pmatrix}2&-6&-13\\-7&9&1\\2&8&1\end{pmatrix}$$

```python
A = np.array([[-2,0,1,0],[1,3,-2,5],[2,4,0,-1]])
B = np.array([[1,2,7],[0,1,-3],[4,-2,1],[0,0,1]])
print(A @ B)
# [[  2  -6 -13]
#  [ -7   9   1]
#  [  2   8   1]]
```

> [!warning] Transcript vs slide
> The transcript misheard several numbers ("1 times 1 is 2", "5 times 1 is 5"). The slide's handwritten working and the final $C$ above match the Python result, so I used the slide.

---

## Part 5 — Properties (00:15:35–00:17:39)

The matrix-vector product is the special case where $B$ is an $n \times 1$ matrix, so the same rules hold (00:15:42–00:16:03).

| Property | In symbols | Said in the lecture |
|---|---|---|
| **Identity is neutral** | $IA = A$ and $AI = A$ | "doesn't matter whether we multiply it from the left or the right as long as the dimensions are correct" (00:16:07–00:16:20) |
| **Commutes with scalars** | $A(cB) = (cA)B = c(AB)$ | "all of these things will be the same" (00:16:20–00:16:38) |
| **Distributes over addition** | $A(B + C) = AB + AC$ | $B$ and $C$ must have the same dimensions (00:16:39–00:16:55) |

> [!warning] Matrix multiplication does **not** commute (00:16:59–00:17:39)
> "$AB$ is not the same as $BA$. And sometimes it's not even defined if the dimensions don't match up." Even for **square** matrices it fails. Slide example:
> $$\begin{pmatrix}1&2\\3&4\end{pmatrix}\begin{pmatrix}1&1\\1&1\end{pmatrix} = \begin{pmatrix}3&3\\7&7\end{pmatrix}, \qquad \begin{pmatrix}1&1\\1&1\end{pmatrix}\begin{pmatrix}1&2\\3&4\end{pmatrix} = \begin{pmatrix}4&6\\4&6\end{pmatrix}$$

The lecture also uses **associativity** later: $(AB)\mathbf{x} = A(B\mathbf{x})$ (00:20:24). It is why one combined matrix works in Part 1.

> [!note] Not from the lecture: the transpose rule
> Session 3.3 states one more rule (00:12:24–00:12:40): $(AB)^T = B^T A^T$. The order **swaps**. Worth knowing now.

---

## Part 6 — The inverse (00:17:39–00:20:43)

"You might be asking, well, if I can multiply matrices, can I also divide by matrices? And the answer is mostly no, but sometimes yes" (00:17:39–00:17:50).

> [!tip] Definition (00:17:55–00:18:30)
> The **inverse** of $A$, written $A^{-1}$, is a matrix with
> $$A A^{-1} = I \quad \text{and} \quad A^{-1} A = I$$

- It only makes sense for **square** matrices (00:18:30–00:18:40).
- Even a square matrix "might not have an inverse. Only some square matrices have that" (00:18:40–00:18:47).

### Use 1: solve $AB = C$ for $B$ (00:18:55–00:19:57)
If $A$ is invertible, multiply both sides **from the left** by $A^{-1}$:

$$AB = C \ \Rightarrow\ A^{-1}AB = A^{-1}C \ \Rightarrow\ IB = A^{-1}C \ \Rightarrow\ B = A^{-1}C$$

The order matters: $A^{-1}$ goes on the **left** of $C$ because it was multiplied on the left.

### Use 2: undo a transformation (00:19:57–00:20:43)
If $\mathbf{y} = A\mathbf{x}$ then $A^{-1}\mathbf{y} = A^{-1}(A\mathbf{x}) = (A^{-1}A)\mathbf{x} = \mathbf{x}$ (associativity). "So $A$ inverse undoes the operation $A$."

---

## Part 7 — When is a matrix invertible? The geometric intuition (00:20:43–00:23:52)

> [!tip] Intuition (00:23:39–00:23:52)
> "A matrix has an inverse if the operation that it does to vectors can be reversed."

**Invertible: a rotation (00:20:49–00:22:03).** The 2D rotation matrix (slide 14) rotates every point counterclockwise about the origin by an angle (30° in the slide):
$$\begin{pmatrix}\cos 30° & -\sin 30°\\ \sin 30° & \cos 30°\end{pmatrix}$$
You can undo it by rotating back, so it has an inverse.

**Not invertible: a squash (00:22:03–00:23:39).** Two slide examples:
$$\begin{pmatrix}\tfrac12 & 1\\ \tfrac12 & 1\end{pmatrix} \qquad \begin{pmatrix}1&0\\-1&0\end{pmatrix}$$
Each squashes the whole plane onto a **line** (the 45° line in the first). "There's multiple points that will be mapped onto this very point. There's no one-to-one correspondence" and so you cannot say where a point on the line "came from" (00:22:45–00:23:08).

> [!note] Not from the lecture: both facts, checked
> - Rotation by 30°: $R^{-1}$ is rotation by $-30°$, and it also equals $R^T$ (this matters in [[08 Eigendecomposition]]).
> - Both squash matrices have $ad - bc = 0$ (the test in Part 9): $\tfrac12\cdot1 - 1\cdot\tfrac12 = 0$ and $1\cdot0 - 0\cdot(-1) = 0$.

---

## Part 8 — What invertibility means for linear systems (00:23:53–00:25:45)

Recall from [[04 Systems of linear equations]]: a system can have no solution, one, or infinitely many. If $A$ is invertible:

> [!tip] Claim (00:24:07–00:24:42)
> For **any** right-hand side $\mathbf{b}$, $A\mathbf{x} = \mathbf{b}$ has **exactly one** solution. "You cannot break the system."

**Proof** (00:24:44–00:25:09): multiply both sides by $A^{-1}$, so $\mathbf{x} = A^{-1}\mathbf{b}$. This always exists and is unique.

**Consequence** (00:25:14–00:25:45): $A\mathbf{x} = \mathbf{0}$ has only $\mathbf{x} = \mathbf{0}$. $\mathbf{0}$ is always a solution, and with a unique solution it must be the only one.

> [!note] Not from the lecture: links to the next lectures
> Eigenvectors ([[06 Eigenvectors and eigenvalues]]) are the **non-zero** solutions of $(A - \lambda I)\mathbf{x} = \mathbf{0}$. That can only happen if $A - \lambda I$ is **not** invertible, and that's the reason eigenvalues are special numbers.

---

## Part 9 — Computing an inverse (00:25:45–00:36:47)

### 2×2 shortcut (00:26:05–00:27:28)
For $A = \begin{pmatrix}a&b\\c&d\end{pmatrix}$ with $ad - cb \ne 0$ (slide 18):

$$A^{-1} = \frac{1}{ad - cb}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$$

"We swap the entries on this diagonal and we negate the entries on the other diagonal" (00:27:08). If $ad - cb = 0$ there is **no** inverse; if it's non-zero there **is** one (00:27:17–00:27:28). Formulas for $3 \times 3$ and up are "very impractical" (00:26:13–00:26:28).

Example (mine): $A = \begin{pmatrix}2&1\\5&3\end{pmatrix}$, $ad - cb = 6 - 5 = 1$, so $A^{-1} = \begin{pmatrix}3&-1\\-5&2\end{pmatrix}$ ✓.

### General method: why it works (00:27:32–00:34:54)
1. **Goal:** find $B$ with $AB = I$ (00:27:41). Look at one column $\mathbf{b}_i$ of $B$. Since column $i$ of $I$ is the standard unit vector $\mathbf{e}_i$, we need
$$A\mathbf{b}_i = \mathbf{e}_i \quad (i = 1, \dots, n)$$
(00:27:51–00:29:44). That is $n$ systems of linear equations, one per column.
2. **Observation (00:30:46–00:31:54):** Gauss-Jordan on the left side never looks at the right side to decide the pivot or the operations. "The decisions of which row are we using now, what is the pivot, which operations are we doing, is totally independent on the right-hand side."
3. **So solve all $n$ at once (00:31:54–00:33:53):** put all the right-hand sides side by side. That's just the **identity matrix**:

$$(A \mid I) \ \xrightarrow{\text{Gauss-Jordan}}\ (\,? \mid ?\,)$$

> [!tip] The outcome (00:33:57–00:34:54)
> - If the **left** side becomes the **identity**, the right side is $A^{-1}$.
> - If the left side ends up any other shape (a row of zeros, a missing pivot), $A$ **is not invertible**.

### The lecture's example (00:34:54–00:36:47)
Invert $A = \begin{pmatrix}3&1&2\\1&0&-3\\0&1&-1\end{pmatrix}$ (slide 22). I redid each step (the lecture shows the results of each step on slides). The lecture's operations in order:

| Step | Operation | Time |
|---|---|---|
| 1 | $R_1 \div 3$ (make the first pivot 1) | 00:35:27 |
| 2 | $R_2 - R_1$ | 00:35:32 |
| 3 | $R_2 \times (-3)$ (second pivot) | 00:35:46 |
| 4 | $R_1 - \tfrac13 R_2$ and $R_3 - R_2$ | 00:35:51 |
| 5 | $R_3 \div (-12)$ (third pivot) | 00:36:12 |
| 6 | clear the third column from $R_1$ and $R_2$ | 00:36:22 |

Start: $\left(\begin{array}{ccc|ccc}3&1&2&1&0&0\\1&0&-3&0&1&0\\0&1&-1&0&0&1\end{array}\right)$

After step 4: $\left(\begin{array}{ccc|ccc}1&0&-3&0&1&0\\0&1&11&1&-3&0\\0&0&-12&-1&3&1\end{array}\right)$

Final: $\left(\begin{array}{ccc|ccc}1&0&0&\tfrac14&\tfrac14&-\tfrac14\\0&1&0&\tfrac1{12}&-\tfrac14&\tfrac{11}{12}\\0&0&1&\tfrac1{12}&-\tfrac14&-\tfrac1{12}\end{array}\right)$

So
$$A^{-1} = \begin{pmatrix}\tfrac14&\tfrac14&-\tfrac14\\\tfrac1{12}&-\tfrac14&\tfrac{11}{12}\\\tfrac1{12}&-\tfrac14&-\tfrac1{12}\end{pmatrix}$$

The lecture's exercise (00:36:47–00:37:05): "multiply $A$ with $A$ inverse and check that the result is the identity matrix."

```python
A = np.array([[3,1,2],[1,0,-3],[0,1,-1]])
Ainv = np.linalg.inv(A)
print(np.round(A @ Ainv, 10))   # identity
print(round(np.linalg.det(A)))  # 12: non-zero, so invertible
```

---

> [!warning] Common slips
> - Multiplying matrices **entry by entry**. That's not the matrix product. Rows go with columns.
> - Not checking the **inner dimensions**. $(2 \times 3)(2 \times 3)$ is undefined.
> - Assuming $AB = BA$.
> - Putting $A^{-1}$ on the wrong side. From $AB = C$, $B = A^{-1}C$, **not** $CA^{-1}$.
> - Thinking every square matrix has an inverse. A zero row after Gauss-Jordan on $(A \mid I)$ means it doesn't.
> - Using the $2 \times 2$ formula on a bigger matrix, or forgetting the factor $\frac{1}{ad - cb}$.
> - Forgetting that every row operation on the left must also be applied to the **whole** right side.

---

## Practice

**1.** $A$ is $2 \times 3$ and $B$ is $3 \times 4$. Is $AB$ defined? What size? Is $BA$ defined?
> [!success]- Answer
> Yes, $AB$ is $2 \times 4$ (inner dimensions $3 = 3$). $BA$ is not defined: $B$ has 4 columns but $A$ has 2 rows.

**2.** Write the transpose of $\begin{pmatrix}1&2&3\\4&5&6\end{pmatrix}$ and say what size it is.
> [!success]- Answer
> $\begin{pmatrix}1&4\\2&5\\3&6\end{pmatrix}$, size $3 \times 2$. Rows become columns.

**3.** Predict: $\begin{pmatrix}1&2\\3&4\end{pmatrix}\begin{pmatrix}0&1\\1&0\end{pmatrix}$ and then $\begin{pmatrix}0&1\\1&0\end{pmatrix}\begin{pmatrix}1&2\\3&4\end{pmatrix}$. What do you notice?
> [!success]- Answer
> First: $\begin{pmatrix}2&1\\4&3\end{pmatrix}$ (the **columns** swapped). Second: $\begin{pmatrix}3&4\\1&2\end{pmatrix}$ (the **rows** swapped). Different results, so the product doesn't commute.

**4.** Using $A$ and $B$ from the lecture example (Part 4), compute only $c_{21}$.
> [!success]- Answer
> Row 2 of $A$ is $(1, 3, -2, 5)$, column 1 of $B$ is $(1, 0, 4, 0)$: $1 + 0 - 8 + 0 = -7$.

**5.** Spot the error: "$A$ and $B$ are both $2 \times 3$, so $AB$ is a $2 \times 3$ matrix."
> [!success]- Answer
> The inner dimensions are $3$ and $2$, which don't match, so $AB$ is **not defined**. (And even when defined, the result takes its rows from $A$ and its columns from $B$.)

**6.** Fill in the blanks: $AA^{-1} = $ ___. If $\mathbf{y} = A\mathbf{x}$ then $\mathbf{x} = $ ___.
> [!success]- Answer
> $AA^{-1} = I$. $\mathbf{x} = A^{-1}\mathbf{y}$.

**7.** Does $\begin{pmatrix}2&4\\1&2\end{pmatrix}$ have an inverse? And find the inverse of $\begin{pmatrix}2&1\\5&3\end{pmatrix}$.
> [!success]- Answer
> First: $ad - cb = 4 - 4 = 0$, so **no inverse**. Second: $ad - cb = 6 - 5 = 1$, so $A^{-1} = \begin{pmatrix}3&-1\\-5&2\end{pmatrix}$.

**8.** Use $A^{-1}$ from question 7 to solve $\begin{pmatrix}2&1\\5&3\end{pmatrix}\mathbf{x} = \begin{pmatrix}1\\2\end{pmatrix}$.
> [!success]- Answer
> $\mathbf{x} = A^{-1}\mathbf{b} = \begin{pmatrix}3&-1\\-5&2\end{pmatrix}\begin{pmatrix}1\\2\end{pmatrix} = \begin{pmatrix}1\\-1\end{pmatrix}$. Check: $2(1) + 1(-1) = 1$ ✓ and $5(1) + 3(-1) = 2$ ✓.

**9.** Why does a rotation matrix have an inverse but the matrix $\begin{pmatrix}1&0\\-1&0\end{pmatrix}$ doesn't?
> [!success]- Answer
> A rotation can be undone by rotating back (every output came from exactly one input). The second matrix squashes the whole plane onto a line, so many inputs land on the same output and you can't tell which one it came from.

**10.** $A$ is invertible and $A\mathbf{x} = \mathbf{0}$. What is $\mathbf{x}$, and why?
> [!success]- Answer
> $\mathbf{x} = \mathbf{0}$. Multiply both sides by $A^{-1}$: $\mathbf{x} = A^{-1}\mathbf{0} = \mathbf{0}$. (Or: the system has a unique solution for every right-hand side and $\mathbf{0}$ is always one.)

**11.** Invert $A = \begin{pmatrix}1&2\\3&7\end{pmatrix}$ using $(A \mid I)$ and Gauss-Jordan. Show the steps.
> [!success]- Answer
> $\left(\begin{array}{cc|cc}1&2&1&0\\3&7&0&1\end{array}\right) \xrightarrow{R_2 - 3R_1} \left(\begin{array}{cc|cc}1&2&1&0\\0&1&-3&1\end{array}\right) \xrightarrow{R_1 - 2R_2} \left(\begin{array}{cc|cc}1&0&7&-2\\0&1&-3&1\end{array}\right)$. So $A^{-1} = \begin{pmatrix}7&-2\\-3&1\end{pmatrix}$. (Check with the $2 \times 2$ formula: $ad - cb = 7 - 6 = 1$ ✓.)

**12.** You run Gauss-Jordan on $(A \mid I)$ for a $3 \times 3$ matrix and the left side ends with a row of zeros. What does that tell you?
> [!success]- Answer
> $A$ is **not invertible**. The left side didn't reach the identity, so there's no $A^{-1}$.

---

## Next
- [[08 Eigendecomposition]] uses $A^{-1}$ (in $A = PDP^{-1}$) and the matrix product.
- Back to [[Analytical Foundations of Data Science/00 Progress]].
