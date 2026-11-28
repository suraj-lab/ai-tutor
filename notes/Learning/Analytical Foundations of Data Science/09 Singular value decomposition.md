---
topic: Analytical Foundations of Data Science (BUCI091H7), Linear algebra 3.3, singular value decomposition
lecture: "~/ai-tutor/lectures/BUCI091H7/33-svd_default.txt"
---
# Singular value decomposition (SVD)

**The question:** eigenvalues need a square matrix. What is the equivalent for a rectangular ($m \times n$) matrix?
**The answer:** the **SVD**, $A = U\Sigma V^T$. $U$ ($m \times m$) and $V$ ($n \times n$) are orthogonal, and $\Sigma$ ($m \times n$) is a rectangular diagonal matrix holding the **singular values**. The singular values are the **square roots of the eigenvalues of $A^TA$** (the Gram matrix). Reading it as a sum of rank-1 matrices, the large singular values carry most of the information, which gives compression and PCA.

> [!tip] The one idea
> A non-square $A$ can't have $A\mathbf{v} = \lambda\mathbf{v}$ (the output has a different size), so it works with **pairs** of vectors:
> $$A\mathbf{v}_i = \sigma_i\mathbf{u}_i \qquad A^T\mathbf{u}_i = \sigma_i\mathbf{v}_i$$
> Stack the pairs as columns and you get $A = U\Sigma V^T$. Equivalently $A = \sigma_1\mathbf{u}_1\mathbf{v}_1^T + \sigma_2\mathbf{u}_2\mathbf{v}_2^T + \dots$, a sum of matrices weighted by $\sigma_i$.

*Timestamps are `hh:mm:ss`. Builds on [[06 Eigenvectors and eigenvalues]], [[07 Matrix multiplication and inverses]] (transpose, orthogonal-style cancelling) and [[08 Eigendecomposition]] (orthogonal matrices, symmetric matrices, compression). Numbers were checked in Python. Slides were read from video frames.*

**Lecture goals (00:00:21–00:00:39):** define singular values; explain how a matrix, its singular values and its Gram matrix relate; define the SVD and explain its components.

---

## Part 1 — Why we need something new: singular vectors (00:00:39–00:04:13)

Review (00:00:45–00:01:08): $\mathbf{v}$ is an eigenvector of $n \times n$ $A$ if $A\mathbf{v} = \lambda\mathbf{v}$. The eigendecomposition gave us compression, "but of course it's limited to square matrices" (00:01:09–00:01:18).

**The obstacle (00:01:18–00:01:44):** for an $m \times n$ matrix, a vector of dimension $n$ goes in and a vector of dimension $m$ comes out. "Whatever is here on the left-hand side could not be the same as on the right-hand side because it has a different dimension."

**The fix: pairs of vectors (00:01:44–00:03:54).** For an $m \times n$ matrix $A$, take $\mathbf{u}$ with $m$ entries and $\mathbf{v}$ with $n$ entries.

> [!tip] Definition (00:02:00–00:03:46)
> $(\mathbf{u}, \mathbf{v})$ is a pair of **singular vectors** with **singular value** $\sigma$ if
> $$A\mathbf{v} = \sigma\mathbf{u} \qquad \text{and} \qquad A^T\mathbf{u} = \sigma\mathbf{v}$$
> - $\mathbf{u}$ ($m$-dimensional) is the **left** singular vector. $\mathbf{v}$ ($n$-dimensional) is the **right** singular vector.
> - Dimensions check: $A\mathbf{v}$ is $(m \times n)(n) \to m$ ✓. $A^T\mathbf{u}$ is $(n \times m)(m) \to n$ ✓.

> [!warning] A slip in the lecture
> At 00:02:50 the lecturer says "we call $v$ the left singular vector". That's a slip: at 00:02:00 he (correctly) says $\mathbf{u}$ is left and $\mathbf{v}$ is right, and at 00:03:21–00:03:46 he explains $\mathbf{u}$ is "left" because $\mathbf{u}^TA$ is the same equation written with $\mathbf{u}$ on the left. **$\mathbf{u}$ is left, $\mathbf{v}$ is right.** Also at 00:04:25 he says "$n \times n$ matrix" where he means $m \times n$.

"This is what we're paying for, you know, not working with square matrices anymore" (00:03:54–00:04:07).

---

## Part 2 — Singular values from the Gram matrix (00:04:13–00:08:47)

> [!tip] Definition: the Gram matrix (00:04:21–00:05:00)
> For an $m \times n$ matrix $A$, the **Gram matrix** is $A^TA$. It's **$n \times n$** (square) and **symmetric**.

Because it's symmetric, [[08 Eigendecomposition]] applies: it has $n$ **real** eigenvalues (all $\ge 0$) and the eigenvectors are **pairwise orthogonal** (00:04:55–00:05:22).

> [!tip] The key connection (00:05:22–00:05:57)
> The **singular values** $\sigma_1, \dots, \sigma_n$ of $A$ are the **square roots of the eigenvalues** of $A^TA$.
> So if you can find eigenvalues of a square matrix, you can find singular values of a non-square one.

> [!warning] A slip in the lecture
> At 00:05:00 he says Gram matrices have "positive" eigenvalues. They're **non-negative**: the lecture's own dog example (below) has an eigenvalue exactly $0$.

### Intuition: dogs and snacks (00:06:03–00:08:47)
Slide 6: rows are **3 dogs**, columns are **4 snacks** (bone, food bowl, ice cream, bar). A $1$ means the dog likes the snack.

$$A = \begin{pmatrix}1&0&1&0\\0&0&1&0\\1&0&1&1\end{pmatrix}$$

"This food in particular seems to be really quite bad. At least none of the dogs likes it" (00:06:59), the second column of zeros.

$A^TA$ is $4 \times 4$. Entry $(i, j)$ is the **dot product of snack $i$'s column with snack $j$'s column**:

$$A^TA = \begin{pmatrix}2&0&2&1\\0&0&0&0\\2&0&3&1\\1&0&1&1\end{pmatrix}$$

- Entry (bone, ice cream) $= 2$: "how many dogs are there which like both" (00:07:50–00:08:04). For 0/1 data it's a count. For other numbers it's "some kind of similarity measure" (00:08:07–00:08:18).
- "We have multiplied out the dog component of our matrix, and we just have the relationship between these two" (00:08:33–00:08:47): the Gram matrix only talks about **features**.
- The all-zero row and column belongs to the snack nobody likes.

```python
import numpy as np
A = np.array([[1,0,1,0],[0,0,1,0],[1,0,1,1]], float)
G = A.T @ A
print(G)                                   # the 4x4 above
ev = np.linalg.eigvalsh(G)[::-1]
print(ev.round(3), np.sqrt(np.clip(ev, 0, None)).round(3))
# [5.049 0.643 0.308 0.   ]   [2.247 0.802 0.555 0.   ]
```

So the three singular values are about $2.25$, $0.80$, $0.55$ (and the fourth eigenvalue of $A^TA$ is $0$, with no matching singular value).

---

## Part 3 — The SVD (00:08:47–00:14:12)

> [!tip] Definition (00:09:01–00:10:39, slide 8)
> The **SVD** of an $m \times n$ matrix $A$ is
> $$A = U\,\Sigma\,V^T$$
> | Matrix | Size | Properties |
> |---|---|---|
> | $U$ | $m \times m$ | **orthogonal** |
> | $\Sigma$ | $m \times n$ (same as $A$) | **rectangular diagonal**; the diagonal holds the singular values of $A$ |
> | $V$ | $n \times n$ | **orthogonal** |

**Orthogonal** (reminder, 00:09:43–00:10:05): $U^TU = I$ and $V^TV = I$, so the inverse is the transpose; any two columns have dot product $0$.

**Rectangular diagonal (00:10:05–00:10:39).** The diagonal runs from the top-left and stops where it hits the edge. Either:
- more rows than columns: the diagonal reaches the right side, with **zero rows** below; or
- more columns than rows: it reaches the bottom, with **zero columns** to the right.

$$\Sigma_{3\times4} = \begin{pmatrix}\sigma_1&0&0&0\\0&\sigma_2&0&0\\0&0&\sigma_3&0\end{pmatrix}$$

### Where are the singular vectors? (00:10:39–00:14:12)
They're the **columns of $U$ and $V$**. Derivation:

1. Start with $A = U\Sigma V^T$. Multiply on the right by $V$ ($V^TV = I$): $AV = U\Sigma$. Column $i$ of this says
$$A\mathbf{v}_i = \sigma_i\mathbf{u}_i \qquad \text{(00:11:01–00:11:51)}$$
2. Multiply on the left by $U^T$: $U^TA = \Sigma V^T$. Transpose both sides with the rule $(XY)^T = Y^TX^T$ (the order swaps, 00:12:07–00:12:55): $A^TU = V\Sigma^T$. Column $i$ says
$$A^T\mathbf{u}_i = \sigma_i\mathbf{v}_i \qquad \text{(00:12:55–00:13:20)}$$

Together these say $(\mathbf{u}_i, \mathbf{v}_i)$ is a singular-vector pair with singular value $\sigma_i$, exactly Part 1.

> [!warning] Not every column is paired (00:13:27–00:13:55)
> $\Sigma$ has $\min(m, n)$ singular values. "One of these two matrices has additional columns that aren't explained by this relationship. And we'll gloss over those here." Only the **first $\min(m,n)$ columns** of $U$ and $V$ form singular-vector pairs.

### The dog example (00:14:12–00:14:56, slide 9)
A computer gives $A = U\Sigma V^T$ with $U$ $3 \times 3$, $\Sigma$ $3 \times 4$, $V^T$ $4 \times 4$ (slide values, rounded):

$$\Sigma = \begin{pmatrix}2.25&0&0&0\\0&0.81&0&0\\0&0&0.55&0\end{pmatrix}$$

```python
U, s, Vt = np.linalg.svd(A)
print(U.shape, s.round(3), Vt.shape)       # (3, 3) [2.247 0.802 0.555] (4, 4)
# check the pair relations from Part 1
print(all(np.allclose(A @ Vt[i], s[i]*U[:, i]) for i in range(3)))     # True: A v_i = sigma_i u_i
print(all(np.allclose(A.T @ U[:, i], s[i]*Vt[i]) for i in range(3)))   # True: A^T u_i = sigma_i v_i
```

> [!warning] Slide vs Python
> The slide prints $0.81$ for the second singular value. It's actually $\sqrt{0.643} = 0.802 \approx 0.80$. A rounding slip on the slide. The slide's signs also differ from NumPy's (the slide's first column of $U$ is negative, NumPy's is positive). That's fine: flipping the sign of **both** $\mathbf{u}_i$ and $\mathbf{v}_i$ leaves $A$ unchanged.

> [!note] Not from the lecture: the unpaired row
> Here $V$ is $4 \times 4$ but there are only 3 singular values, so one column of $V$ is unpaired. In this example it's $(0, 1, 0, 0)$: it points at the "bad food" feature, the one nobody likes (a zero eigenvalue of $A^TA$). It lines up with the column of zeros in $\Sigma$. You can see it as the bottom row of the slide's $V^T$: $(0, 1, 0, 0)$.

---

## Part 4 — The SVD as a sum of rank-1 matrices (00:14:56–00:19:36)

The lecturer multiplies it out (00:14:56–00:17:04). Because $\Sigma$ is diagonal, $\sigma_i$ only ever multiplies the $i$-th column of $U$ and the $i$-th row of $V^T$:

$$A = \sigma_1\,\mathbf{u}_1\mathbf{v}_1^T + \sigma_2\,\mathbf{u}_2\mathbf{v}_2^T + \sigma_3\,\mathbf{u}_3\mathbf{v}_3^T$$

(Each term: an $m \times 1$ column times a $1 \times n$ row, giving an $m \times n$ matrix. A "three-by-one" times "one-by-four" gives "three-by-four" (00:17:21–00:17:53).) The slide labels the columns of $V$ as $\mathbf{v}_i$ and uses $\mathbf{v}_i^T$ as a row.

**Why this matters (00:18:08–00:19:36):**
- The vectors are normalised, so the entries of each $\mathbf{u}_i\mathbf{v}_i^T$ are all "comparable" in size (between $-1$ and $1$).
- "The really important bit is how big are these singular values." $\sigma_i$ sets how much each term counts.
- Keep only the first term: "first-order approximation". Add the second: closer. Use all three: the whole matrix.

| Terms kept | Approximation of the dog matrix (checked in Python) | Distance from $A$ |
|---|---|---|
| $\sigma_1$ only | $\begin{pmatrix}0.79&0&0.98&0.44\\0.44&0&0.54&0.24\\0.98&0&1.22&0.54\end{pmatrix}$ | 0.98 |
| $\sigma_1 + \sigma_2$ | closer (e.g. top-left $0.70$, target $1$) | 0.55 |
| all three | exactly $A$ | $\approx 0$ |

*(Distance = the Frobenius norm of $A - A_k$. It isn't in the lecture; it's just a number to show the error shrinking.)*

```python
for k in (1, 2, 3):
    Ak = (U[:, :k] * s[:k]) @ Vt[:k]        # sum of the first k terms sigma_i u_i v_i^T
    print(k, np.linalg.norm(A - Ak).round(3))
# 1 0.975
# 2 0.555
# 3 0.0
```

---

## Part 5 — How to compute it (00:19:36–00:21:42)

The lecturer outlines the idea and skips "a bunch of special cases that are a bit nasty" (00:19:49–00:20:05).

| Step | What | From |
|---|---|---|
| 1 | Form the Gram matrix $A^TA$ and find its **eigenvalues** $\lambda_i$ and **eigenvectors** $\mathbf{v}_i$ | 00:20:26–00:20:48 |
| 2 | **$V$** has the $\mathbf{v}_i$ as columns. **$\Sigma$** has $\sigma_i = \sqrt{\lambda_i}$ on its diagonal | 00:20:39–00:21:07 |
| 3 | **$\mathbf{u}_i = \dfrac{A\mathbf{v}_i}{\sigma_i}$**, from $A\mathbf{v}_i = \sigma_i\mathbf{u}_i$ | 00:21:07–00:21:35 |
| 4 | The matrix isn't complete yet: add extra columns while keeping orthogonality, using "the Gram-Schmidt orthogonalization procedure, if I remember correctly" | 00:20:05–00:20:24 |

"But this is the general idea" (00:21:39).

**Small worked example (mine).** $A = \begin{pmatrix}2&0\\0&1\\0&0\end{pmatrix}$ ($3 \times 2$).
1. $A^TA = \begin{pmatrix}4&0\\0&1\end{pmatrix}$ with eigenvalues $4, 1$ and eigenvectors $\mathbf{v}_1 = (1, 0)$, $\mathbf{v}_2 = (0, 1)$.
2. $\sigma_1 = 2$, $\sigma_2 = 1$.
3. $\mathbf{u}_1 = A\mathbf{v}_1/2 = (2, 0, 0)/2 = (1, 0, 0)$ and $\mathbf{u}_2 = A\mathbf{v}_2/1 = (0, 1, 0)$.
4. $U$ is $3 \times 3$ but only two columns are found. Step 4 adds a third that's orthogonal to both: $(0, 0, 1)$.

NumPy confirms: singular values $[2, 1]$, and $U$ is the $3 \times 3$ identity.

---

## Part 6 — Application 1: compression (00:21:42–00:25:07)

Same idea as the eigendecomposition ([[08 Eigendecomposition]] Part 6): compute the SVD, **set smaller singular values to zero**, and drop the matching columns of $U$ and rows of $V^T$ (they're multiplied by zero) to get much smaller matrices (00:21:45–00:22:22).

**The Rosetta picture again (00:22:22–00:25:07).** This time it's not square, so the eigendecomposition couldn't do it but the SVD can.
- First 20 singular values: a rough picture. First 100: "pretty much the whole picture". All (~750): the original.
- Each term $\sigma_i\mathbf{u}_i\mathbf{v}_i^T$ is an image. The first captures large-scale structure; later ones add finer and finer detail, until the last looks "almost gray" because the pixels "alternate so quick between black and white" (00:23:25–00:23:53).
- So "the large scale details are encoded in the first singular values and the fine grain details are encoded by the smaller singular values", and leaving the small ones out leaves "a relatively good approximation" (00:23:53–00:24:13).

> [!tip] SVD vs eigendecomposition for compression (00:24:34–00:25:07)
> Comparing with the previous slide, "picking relatively few singular values gives us a very good representation in contrast to picking the same amount of eigenvalues." The SVD "is usually the better approach when it comes to data compression", with "some deep underlying reasons for that, which we can't get into".

---

## Part 7 — Application 2: principal component analysis (PCA) (00:25:07–00:27:40)

Context (00:25:07–00:26:06): in future you'll meet **PCA**. You want "the dimensions in your data that are most relevant". Often the best directions don't line up with the coordinate axes. You want new features that explain the differences between data points better, and the direction of **most variance** is the interesting one. "We can use the singular value decomposition to do that."

**The slide (slide 16):** $100$ points in 2D, stored in a $100 \times 2$ data matrix $A$ (rows = samples, columns = features $x$, $y$). The SVD has:
- $U$: $100 \times 100$ (not written out).
- $\Sigma$: $100 \times 2$ with singular values $10.86$ and $5.05$ (the rest of $\Sigma$ is zero rows).
- $V^T = \begin{pmatrix}-0.704&-0.710\\-0.710&0.704\end{pmatrix}$.

"The interesting thing really is the **rows of $V^T$**" (00:26:42–00:26:54):
- Row 1, $(-0.704, -0.710)$, is the **principal component**: the direction along the cloud (the 45° diagonal) where the variance is largest (00:26:59–00:27:11).
- Row 2 is orthogonal to it and "explains the other dimension" (00:27:11–00:27:15).
- Rotating the data into the $\mathbf{v}_1, \mathbf{v}_2$ axes makes it "a nice circular cloud" (00:27:15–00:27:40).

> [!note] Not from the lecture
> - The overall sign is arbitrary (flip $\mathbf{v}_1$ and $\mathbf{u}_1$ together), so $(+0.704, +0.710)$ would be the same direction.
> - PCA is normally run on data with the **mean subtracted** from each column. The lecture doesn't say so; the plotted cloud looks centred on the origin. Check when you meet PCA properly.

---

## Eigendecomposition vs SVD

| | Eigendecomposition | SVD |
|---|---|---|
| Matrices | square, diagonalizable only | **any** $m \times n$ matrix |
| Formula | $A = PDP^{-1}$ | $A = U\Sigma V^T$ |
| Special numbers | eigenvalues $\lambda_i$ (can be negative) | singular values $\sigma_i = \sqrt{\lambda_i(A^TA)}$ |
| Vectors | eigenvectors, one per $\lambda$: $A\mathbf{x} = \lambda\mathbf{x}$ | **pairs** $(\mathbf{u}_i, \mathbf{v}_i)$: $A\mathbf{v}_i = \sigma_i\mathbf{u}_i$ |
| Extra matrices | $P$ merely invertible | $U$ and $V$ **orthogonal** |
| Compression | needs many more terms | usually good with few terms (lecturer, 00:24:51) |

---

> [!warning] Common slips
> - Calling $\mathbf{v}$ the *left* singular vector. $\mathbf{u}$ is left ($m$-dim), $\mathbf{v}$ is right ($n$-dim).
> - Forgetting the **square root**: $\sigma_i = \sqrt{\lambda_i}$, not $\lambda_i$.
> - Using the wrong shapes. For $m \times n$: $U$ is $m \times m$, $V$ is $n \times n$, $\Sigma$ is $m \times n$. And $V^T$ is what appears in the formula, not $V$.
> - Reading **rows of $V$** as the right singular vectors. They're the **columns of $V$**, i.e. the rows of $V^T$.
> - Expecting $\min(m,n)$ columns to fill $U$ and $V$. The rest are extra columns not paired with a singular value.
> - Treating the singular values as the entries of $A$'s diagonal. They come from $A^TA$.
> - Believing the first few terms are always enough. How many you keep depends on how quickly the singular values drop.

---

## Practice

**1.** $A$ is $5 \times 3$. What are the sizes of $U$, $\Sigma$, $V^T$? How many singular values are there?
> [!success]- Answer
> $U$ is $5 \times 5$, $\Sigma$ is $5 \times 3$, $V^T$ is $3 \times 3$. There are $\min(5, 3) = 3$ singular values.

**2.** What size is the Gram matrix $A^TA$ for a $5 \times 3$ matrix $A$? Why is it symmetric?
> [!success]- Answer
> $3 \times 3$ ($A^T$ is $3 \times 5$, times $A$ which is $5 \times 3$). Symmetric: entry $(i, j)$ is the dot product of columns $i$ and $j$ of $A$, which equals entry $(j, i)$.

**3.** The eigenvalues of $A^TA$ are $9$, $4$ and $0$, where $A$ is $2 \times 3$. What are the singular values?
> [!success]- Answer
> $\sqrt9 = 3$ and $\sqrt4 = 2$. There are $\min(2, 3) = 2$ singular values, so the zero eigenvalue doesn't give one. (Example: $A = \begin{pmatrix}3&0&0\\0&2&0\end{pmatrix}$.)

**4.** In the dog/snack example, the $(\text{bone}, \text{ice cream})$ entry of $A^TA$ is $2$. What does it mean? What does the row of zeros tell you?
> [!success]- Answer
> Two dogs like both bone and ice cream. The row (and column) of zeros belongs to the snack no dog likes: its column in $A$ is all zeros, so its dot product with every column is zero.

**5.** Each term $\sigma_i\mathbf{u}_i\mathbf{v}_i^T$ for the $3 \times 4$ dog matrix: what size is it, and how many such terms are there?
> [!success]- Answer
> A $3 \times 1$ column times a $1 \times 4$ row gives a **$3 \times 4$** matrix. There are 3 terms (one per singular value). They add up to $A$.

**6.** For $A = \begin{pmatrix}2&0\\0&1\\0&0\end{pmatrix}$, find the singular values and one singular-vector pair. Check both defining equations.
> [!success]- Answer
> $\sigma_1 = 2$, $\sigma_2 = 1$. For the first pair, $\mathbf{u}_1 = (1, 0, 0)$, $\mathbf{v}_1 = (1, 0)$: $A\mathbf{v}_1 = (2, 0, 0) = 2\mathbf{u}_1$ ✓ and $A^T\mathbf{u}_1 = (2, 0) = 2\mathbf{v}_1$ ✓.

**7.** Spot the error: "$\mathbf{v}$ is the left singular vector since it multiplies $A$ from the right."
> [!success]- Answer
> $\mathbf{v}$ is the **right** singular vector ($A\mathbf{v}$, an $n$-dimensional input). $\mathbf{u}$ is the **left** one ($m$-dimensional, and $\mathbf{u}^TA = \sigma\mathbf{v}^T$ puts it on the left).

**8.** Spot the error: "the singular values of $A$ are the eigenvalues of $A^TA$."
> [!success]- Answer
> They're the **square roots** of those eigenvalues.

**9.** Follow the recipe to find the SVD pieces for $A = \begin{pmatrix}1&1\\1&1\\0&0\end{pmatrix}$ as far as you can: $A^TA$, $\sigma_1$, $\mathbf{v}_1$ and $\mathbf{u}_1$.
> [!success]- Answer
> $A^TA = \begin{pmatrix}2&2\\2&2\end{pmatrix}$, eigenvalues $4$ and $0$, so $\sigma_1 = 2$ (the second singular value is $0$). Eigenvector for $4$: $\mathbf{v}_1 = \tfrac1{\sqrt2}(1, 1)$. Then $\mathbf{u}_1 = A\mathbf{v}_1/\sigma_1 = \tfrac1{\sqrt2}(1, 1, 0)$. (For $\sigma_2 = 0$ you can't divide by it. This is one of the "special cases" the lecture glosses over, 00:19:49.)

**10.** Singular values are $2.25$, $0.81$, $0.55$. Which term dominates, and what happens if you keep only that one?
> [!success]- Answer
> The $\sigma_1 = 2.25$ term. Keeping only it gives a first-order approximation: the rough structure with the finer detail missing (for the dog matrix it still misses a fair amount, with error about $0.98$ at this size).

**11.** Why can the SVD compress a **non-square** image but the eigendecomposition can't?
> [!success]- Answer
> The eigendecomposition needs a square, diagonalizable matrix. The SVD $A = U\Sigma V^T$ exists for every $m \times n$ matrix. The lecturer also says it needs far fewer terms for a good picture (00:24:34–00:25:07).

**12.** In the PCA example, $V^T$'s first row is $(-0.704, -0.710)$. What does it represent?
> [!success]- Answer
> The **principal component**: the direction (about the 45° diagonal) along which the data has the most variance. The second row is the orthogonal direction.

---

## Next
- Back to [[Analytical Foundations of Data Science/00 Progress]], and the week's teaching plan: [[10 Week 3 teaching prep]].


We stopped after Task 2. Next is **Task 3: singular value decomposition (SVD)**. We’ll stick to the lecture notes and their methods, and focus on the straightforward parts as agreed.

I’ve linked **“09 Singular value decomposition”** in Obsidian for now.

Could you share the wording or a photo of Task 3 so we can pick the first straightforward part?

I haven’t synced the notes from the other machine; a pull needs your approval.

---
---


We’ll do **(a) and (b)**, and skip (c).

The lecture’s definition says \(A\mathbf v_1=\sigma_1\mathbf u_1\) (lecture 3.3, 00:02:00–00:03:46). Let’s start with the left side:

\[
A\mathbf v_1=
\begin{pmatrix}
0&-1\\
1&0\\
0&3
\end{pmatrix}
\begin{pmatrix}1\\0\end{pmatrix}
\]

What vector do you get?

---
---


We’re finding **\(\sigma_1\)**: the number that connects the two given vectors through the matrix.

First, we multiply \(A\) by \(\mathbf v_1\). Each row of \(A\) gives one entry of the answer:

\[
\begin{pmatrix}
0&-1\\
1&0\\
0&3
\end{pmatrix}
\begin{pmatrix}1\\0\end{pmatrix}
=
\begin{pmatrix}
0(1)+(-1)(0)\\
?\\
?
\end{pmatrix}
\]

What does the **first entry**, \(0(1)+(-1)(0)\), equal?

---
---


Yes, **0**.

For the second entry, use the second row \((1,0)\):

\[
A\mathbf v_1=
\begin{pmatrix}
0\\
1(1)+0(0)\\
?
\end{pmatrix}
\]

What is the second entry?

---
---


Yes, **1**.

The last row is \((0,3)\):

\[
A\mathbf v_1=
\begin{pmatrix}
0\\
1\\
0(1)+3(0)
\end{pmatrix}
\]

What is the last entry?

---
---


Yes. So we have:

\[
A\mathbf v_1=\begin{pmatrix}0\\1\\0\end{pmatrix}
\qquad
\mathbf u_1=\begin{pmatrix}0\\1\\0\end{pmatrix}
\]

The lecture says \(A\mathbf v_1=\sigma_1\mathbf u_1\).

What number \(\sigma_1\) would you multiply \(\mathbf u_1\) by to get \(A\mathbf v_1\)?

---
---


Correct: \(\sigma_1=1\). The two vectors are identical, so the multiplier is 1.

How sure did you feel about that step?

---
---


\(\sigma\) (the Greek letter **sigma**) is the **singular value**: the number that scales the vector \(\mathbf u\).

For the first pair, the lecture’s relationship is:

\[
A\mathbf v_1=\sigma_1\mathbf u_1
\qquad
\begin{pmatrix}0\\1\\0\end{pmatrix}
=1\begin{pmatrix}0\\1\\0\end{pmatrix}
\]

So **\(\sigma_1=1\)**. It’s the multiplier we just found—not a separate calculation.

For the second pair, we’ll use the same relationship: \(A\mathbf v_2=\sigma_2\mathbf u_2\).

\[
A\mathbf v_2=
\begin{pmatrix}
0&-1\\
1&0\\
0&3
\end{pmatrix}
\begin{pmatrix}0\\1\end{pmatrix}
\]

Can you multiply the matrix by \(\mathbf v_2\) to find the resulting vector?

---
---


Yes—I’m asking you to multiply the matrix by the vector:

\[
\begin{pmatrix}
0&-1\\
1&0\\
0&3
\end{pmatrix}
\begin{pmatrix}0\\1\end{pmatrix}
=
\begin{pmatrix}
?\\?\\?
\end{pmatrix}
\]

Would you like to try all three rows yourself, or go one row at a time?

---
---


Let’s check the **first row** together. The numbers are \((0,-1)\) and the vector is \(\begin{pmatrix}0\\1\end{pmatrix}\), so the first entry is:

\[
0(0)+(-1)(1)
\]

What does that equal?

---
---


Correct, **\(-1\)**.

The second row is \((1,0)\), so the next entry is:

\[
1(0)+0(1)
\]

What does that equal?

---
---


Correct. The last row gives \(0(0)+3(1)=3\), so:

\[
A\mathbf v_2=\begin{pmatrix}-1\\0\\3\end{pmatrix}
\qquad
\mathbf u_2=\begin{pmatrix}-1/\sqrt{10}\\0\\3/\sqrt{10}\end{pmatrix}
\]

Using \(A\mathbf v_2=\sigma_2\mathbf u_2\), what number would you multiply \(\mathbf u_2\) by to get \(\begin{pmatrix}-1\\0\\3\end{pmatrix}\)?

---
---


You’re right—I jumped straight into the calculation. Let’s start from the beginning and build up to the paper.

### What is SVD for?

The lecture starts with a problem: **eigenvectors work with square matrices**, but not every matrix is square.

Our paper’s matrix has **3 rows and 2 columns**:

\[
A=\begin{pmatrix}
0&-1\\
1&0\\
0&3
\end{pmatrix}
\]

A two-entry vector goes in. When we multiply it by \(A\), how many entries come out?

---
---


Yes, **3**: one from each row.

That’s the problem the lecture points out: the input has **2 entries**, but the output has **3**, so they cannot be the same vector multiplied by a number.

The lecture’s solution is to use a **pair of vectors**: \(\mathbf v\) goes into \(A\), and the result is a multiple of \(\mathbf u\):

\[
\underbrace{A\mathbf v}_{\text{output}}=\sigma\mathbf u
\]

Here, \(\sigma\) is the number multiplying \(\mathbf u\).

For our matrix \(A\), how many entries must \(\mathbf u\) have?

---
---


Yes, **3**. It must match the three-entry output.

So the lecture’s relationship is:

\[
\underbrace{A}_{3\text{ rows, }2\text{ columns}}
\underbrace{\mathbf v}_{2\text{ entries}}
=
\sigma
\underbrace{\mathbf u}_{3\text{ entries}}
\]

The paper gives us both vectors in each pair. Our job in part (a) is to find **\(\sigma\)**: the number that makes the two sides equal.

Does that make sense so far?

---
---


Good. One more piece from the lecture: the pair also has a relationship going the other way:

\[
A^T\mathbf u=\sigma\mathbf v
\]

\(A^T\) means **transpose**: swap the rows and columns of \(A\).

Our matrix is:

\[
A=\begin{pmatrix}
0&-1\\
1&0\\
0&3
\end{pmatrix}
\]

What would its **first row** become in \(A^T\)?

---
---


Almost—when we transpose, a **row becomes a column**, not another row.

The first row of \(A\) is \((0,-1)\). It becomes the **first column** of \(A^T\):

\[
A=\begin{pmatrix}
\boxed{0}&\boxed{-1}\\
1&0\\
0&3
\end{pmatrix}
\quad\longrightarrow\quad
A^T=\begin{pmatrix}
\boxed{0}&?&?\\
\boxed{-1}&?&?
\end{pmatrix}
\]

The second row of \(A\) is \((1,0)\). What will the **second column** of \(A^T\) be?

---
---


The **second row supplies the numbers**, yes. But in \(A^T\), we write those numbers **vertically** as a column:

\[
\text{second row of }A:\quad (1,\ 0)
\qquad\longrightarrow\qquad
\text{second column of }A^T:\quad
\begin{pmatrix}1\\0\end{pmatrix}
\]

The last row of \(A\) is \((0,3)\). Written vertically, what would its column look like?

---
---


Exactly. Putting the three columns together:

\[
A=
\begin{pmatrix}
0&-1\\
1&0\\
0&3
\end{pmatrix}
\qquad
A^T=
\begin{pmatrix}
0&1&0\\
-1&0&3
\end{pmatrix}
\]

We’ve swapped rows and columns: \(A\) is \(3\times2\), while \(A^T\) is \(2\times3\).

How sure do you feel about the transpose now?

---
---


Good. The lecture defines a **singular-vector pair** using both relationships:

\[
A\mathbf v=\sigma\mathbf u
\qquad\text{and}\qquad
A^T\mathbf u=\sigma\mathbf v
\]

The same number \(\sigma\) appears in both. The paper calls \(\mathbf u\) the **left** singular vector and \(\mathbf v\) the **right** singular vector.

Using the first relationship, if multiplying \(A\mathbf v\) gives **twice** \(\mathbf u\), what is \(\sigma\)?

---
---


Correct: **\(\sigma=2\)**. It’s the multiplier connecting the result to \(\mathbf u\).

In the paper, there are **two pairs**: \((\mathbf u_1,\mathbf v_1)\) and \((\mathbf u_2,\mathbf v_2)\). Each pair has its own multiplier, \(\sigma_1\) or \(\sigma_2\).

We already found the first one together:

\[
A\mathbf v_1=
\begin{pmatrix}0\\1\\0\end{pmatrix}
=\mathbf u_1
\qquad\Rightarrow\qquad \sigma_1=1
\]

Would you like to revisit how we got that, or move on to the second pair?

---
---


For the first pair, the paper gives us:

\[
A=\begin{pmatrix}
0&-1\\
1&0\\
0&3
\end{pmatrix},
\qquad
\mathbf v_1=\begin{pmatrix}1\\0\end{pmatrix},
\qquad
\mathbf u_1=\begin{pmatrix}0\\1\\0\end{pmatrix}
\]

We want \(\sigma_1\), the multiplier in:

\[
A\mathbf v_1=\sigma_1\mathbf u_1
\]

First, we find \(A\mathbf v_1\). Using the **first row** of \(A\), what is \(0(1)+(-1)(0)\)?

---
---


Correct: **0**.

The second row of \(A\) is \((1,0)\). With \(\mathbf v_1=\begin{pmatrix}1\\0\end{pmatrix}\), the second entry is:

\[
1(1)+0(0)
\]

What does that equal?

---
---


Yes, **1**.

The third row is \((0,3)\). The third entry is:

\[
0(1)+3(0)
\]

What does that equal?

---
---


Correct. Putting the three entries together:

\[
A\mathbf v_1=\begin{pmatrix}0\\1\\0\end{pmatrix}
\qquad\text{and}\qquad
\mathbf u_1=\begin{pmatrix}0\\1\\0\end{pmatrix}
\]

The relationship is \(A\mathbf v_1=\sigma_1\mathbf u_1\). What number multiplies \(\mathbf u_1\) to give the result on the left?

---
---


Correct: **\(\sigma_1=1\)**. The result and \(\mathbf u_1\) are identical, so the multiplier is 1.

How sure do you feel about finding \(\sigma_1\) now?

---
---


Good. For the second pair, the paper gives:

\[
\mathbf v_2=\begin{pmatrix}0\\1\end{pmatrix}
\qquad
\mathbf u_2=\begin{pmatrix}-1/\sqrt{10}\\0\\3/\sqrt{10}\end{pmatrix}
\]

We use the same relationship, \(A\mathbf v_2=\sigma_2\mathbf u_2\). First, find:

\[
A\mathbf v_2=
\begin{pmatrix}
0&-1\\
1&0\\
0&3
\end{pmatrix}
\begin{pmatrix}0\\1\end{pmatrix}
\]

What three-entry vector do you get?

---
---


Correct:

\[
A\mathbf v_2=\begin{pmatrix}-1\\0\\3\end{pmatrix}
\]

Now compare it with the given \(\mathbf u_2\):

\[
\begin{pmatrix}-1\\0\\3\end{pmatrix}
=\sigma_2
\begin{pmatrix}
-1/\sqrt{10}\\
0\\
3/\sqrt{10}
\end{pmatrix}
\]

Looking at the first entry: what would you multiply \(-1/\sqrt{10}\) by to get \(-1\)?

---
---


Good question. I should have been clearer: **the equation** \(A\mathbf v=\sigma\mathbf u\) is from the lecture (3.3, 00:02:11–00:02:49), but finding \(\sigma\) by comparing entries was **my application of that definition**, not a worked method the lecturer showed.

The method he explicitly gives for *computing* singular values is to find the eigenvalues of \(A^TA\), then take their square roots (00:05:22–00:05:57). Let’s follow that method instead.

We already found \(A^T\), so the first step is:

\[
A^TA=
\begin{pmatrix}
0&1&0\\
-1&0&3
\end{pmatrix}
\begin{pmatrix}
0&-1\\
1&0\\
0&3
\end{pmatrix}
\]

We haven’t calculated this product yet. Would you like to work through it one entry at a time?

---
---


You’re right. I used my own approach after you explicitly asked for lecture methods only. I’m sorry.

From here, I’ll check the lecture before choosing a method and tell you if it doesn’t show how to do a step. I won’t substitute my own method.

For part (a), the lecture’s stated method is: **find the eigenvalues of \(A^TA\), then take their square roots** (lecture 3.3, 00:05:22–00:05:57).

Would you like to restart part (a) using that method?

---
---


We’ll start with the **Gram matrix**, \(A^TA\), as the lecture does.

\[
A^TA=
\begin{pmatrix}
0&1&0\\
-1&0&3
\end{pmatrix}
\begin{pmatrix}
0&-1\\
1&0\\
0&3
\end{pmatrix}
\]

For the **top-left entry**, multiply the first row by the first column:

\[
0(0)+1(1)+0(0)
\]

What does that equal?

---
---
