---
topic: Analytical Foundations of Data Science (BUCI091H7), Linear algebra 3.2, eigendecomposition and spectral decomposition
lecture: "~/Projects/ai-tutor/lectures/BUCI091H7/32-eigendecomp_default.txt"
---
# Eigendecomposition and spectral decomposition

**The question:** can we rewrite a matrix $A$ so that what it does to a vector becomes simple?
**The answer:** for many square matrices, yes: $A = PDP^{-1}$, where $D$ is **diagonal** (the eigenvalues) and the columns of $P$ are the **eigenvectors**. Read it as three steps: switch to the eigenvector coordinate system ($P^{-1}$), **scale** each coordinate ($D$), switch back ($P$). For a **real symmetric** matrix the inverse is just the transpose: $A = PDP^T$, the **spectral decomposition**.

> [!tip] The one idea
> $A\mathbf{x}$ in three moves: **change coordinates → scale each coordinate by an eigenvalue → change back.**
> - The first and last moves are only changes of coordinates. "In the middle is what's really happening" (00:16:58).
> - Because $D$ is diagonal, $A^k = PD^kP^{-1}$, and $D^k$ just raises each diagonal entry to the power $k$.
> - Keeping only the largest $|\lambda|$ gives a compressed approximation of the matrix.

*Timestamps are `hh:mm:ss`. Builds on [[06 Eigenvectors and eigenvalues]], [[07 Matrix multiplication and inverses]], and the dot product ([[01 Vectors]], [[02 Vectors and geometry]]). Numbers were checked in Python. Slides were read from video frames.*

**Lecture goals (00:00:25–00:00:46):** decompose a vector along orthogonal vectors; define the spectral and eigen decompositions; understand orthogonal matrices; explain the difference between the two decompositions.

---

## Part 1 — Decomposing a vector (00:00:55–00:05:39)

A **linear combination** is "simply a summation of other vectors and we're allowed to scale each of those vectors" (00:01:02–00:01:15). The task: write $\mathbf{u} = a\mathbf{v} + b\mathbf{w}$ and find the scalars $a, b$.

**Simplifying assumptions (00:01:33–00:02:01):**
- $\mathbf{v}$ and $\mathbf{w}$ are **orthogonal**: $\mathbf{v}\cdot\mathbf{w} = 0$ (a 90° angle).
- Both are **unit vectors** (length 1). "Not a huge restriction": you can always scale to unit length.

**The geometry (00:02:01–00:03:44):** drop perpendiculars from the tip of $\mathbf{u}$ onto the lines of $\mathbf{v}$ and $\mathbf{w}$. That makes a rectangle and right triangles. The length along $\mathbf{v}$ is $\cos\theta \cdot |\mathbf{u}|$. Replace the cosine using the dot product ([[02 Vectors and geometry]]):
$$\cos\theta = \frac{\mathbf{u}\cdot\mathbf{v}}{|\mathbf{u}|\,|\mathbf{v}|}$$
With $|\mathbf{v}| = 1$, the $|\mathbf{u}|$ cancels, leaving just $\mathbf{u}\cdot\mathbf{v}$.

> [!tip] Result (00:03:54–00:04:16)
> $$\mathbf{u} = (\mathbf{v}\cdot\mathbf{u})\,\mathbf{v} + (\mathbf{w}\cdot\mathbf{u})\,\mathbf{w}$$
> The coefficients are just **dot products**.

- Without unit vectors you'd divide by $|\mathbf{v}|$ and $|\mathbf{w}|$ (00:04:22–00:04:33).
- Without orthogonality "you can still do this but it becomes much more complicated; you essentially have to solve a set of linear equations" (00:04:40–00:04:50).

**General case (00:04:50–00:05:39):** pairwise orthogonal unit vectors $\mathbf{v}_1, \dots, \mathbf{v}_d$ and a $\mathbf{u}$ that *can* be written as a combination of them:
$$\mathbf{u} = (\mathbf{v}_1\cdot\mathbf{u})\mathbf{v}_1 + (\mathbf{v}_2\cdot\mathbf{u})\mathbf{v}_2 + \dots + (\mathbf{v}_d\cdot\mathbf{u})\mathbf{v}_d$$
"It's always possible that you have a vector that can't be expressed" (00:05:15–00:05:21): the formula only holds **if** $\mathbf{u}$ is such a combination.

### As two matrix products (00:05:39–00:07:23)
Put the $\mathbf{v}_i$ as **rows** of one matrix and as **columns** of another (slide 9):

$$\underbrace{\begin{pmatrix}\mathbf{v}_1 & \cdots & \mathbf{v}_d\end{pmatrix}}_{\text{columns}}\underbrace{\begin{pmatrix}\mathbf{v}_1^T\\\vdots\\\mathbf{v}_d^T\end{pmatrix}}_{\text{rows}}\mathbf{u} = \begin{pmatrix}\mathbf{v}_1 & \cdots & \mathbf{v}_d\end{pmatrix}\begin{pmatrix}\mathbf{v}_1\cdot\mathbf{u}\\\vdots\\\mathbf{v}_d\cdot\mathbf{u}\end{pmatrix} = (\mathbf{v}_1\cdot\mathbf{u})\mathbf{v}_1 + \dots$$

- **Right matrix times $\mathbf{u}$:** each row times $\mathbf{u}$ is a dot product, so you get all the coefficients in one vector (00:05:54–00:06:24).
- **Left matrix times that vector:** the "columns view" from [[03 Matrices]]: each column times its entry, summed (00:07:08–00:07:23).

Example (mine): $\mathbf{u} = (5, 5)$, $\mathbf{v} = (\tfrac35, \tfrac45)$, $\mathbf{w} = (-\tfrac45, \tfrac35)$. These are unit and orthogonal, and $\mathbf{u}\cdot\mathbf{v} = 7$, $\mathbf{u}\cdot\mathbf{w} = -1$. So $\mathbf{u} = 7\mathbf{v} - \mathbf{w}$: $(4.2, 5.6) + (0.8, -0.6) = (5, 5)$ ✓.

```python
import numpy as np
u = np.array([5, 5.]); v = np.array([.6, .8]); w = np.array([-.8, .6])
print(u @ v, u @ w)             # 7.0 -1.0
print(7*v - 1*w)                # [5. 5.]
```

---

## Part 2 — Diagonalizable matrices and the eigendecomposition (00:07:32–00:09:29)

> [!tip] Definition (00:07:32–00:08:04, slide 11)
> An $n \times n$ matrix $A$ is **diagonalizable** if there is an invertible $n \times n$ matrix $P$ and a diagonal $n \times n$ matrix $D$ with
> $$A = PDP^{-1}$$
> A **diagonal** matrix has non-zero entries only on the diagonal (00:07:51).

The **eigendecomposition** (00:08:31–00:09:08): the diagonal entries of $D$ are the **eigenvalues** $\lambda_1, \dots, \lambda_n$ of $A$, and the columns of $P$ are the corresponding **eigenvectors** $\mathbf{e}_1, \dots, \mathbf{e}_n$ (see [[06 Eigenvectors and eigenvalues]]):

$$A = \begin{pmatrix}\mathbf{e}_1 & \cdots & \mathbf{e}_n\end{pmatrix}\begin{pmatrix}\lambda_1 & & \\ & \ddots & \\ & & \lambda_n\end{pmatrix}P^{-1}$$

"$P^{-1}$ doesn't really have a nice structure" in general (00:08:57). The order matters: eigenvector $\mathbf{e}_i$ in column $i$ goes with $\lambda_i$ in position $i$.

> [!warning] Not every matrix qualifies (00:09:14–00:09:29)
> "Just remember not every $n \times n$ matrix is diagonalizable." The conditions involve eigenvalue multiplicities, which the lecture skips.

> [!note] Not from the lecture
> - The lecture calls the eigendecomposition "a special case" of diagonalizable (00:08:31). In standard usage, they are the same statement: if $A = PDP^{-1}$ with $D$ diagonal, the columns of $P$ and entries of $D$ *are* eigenvectors and eigenvalues. I'd treat "eigendecomposition" as the name for the decomposition when it exists.
> - A standard example that fails: $\begin{pmatrix}1&1\\0&1\end{pmatrix}$ has eigenvalue 1 twice but only one eigenvector direction, so you can't fill $P$ with two independent columns.

---

## Part 3 — Orthogonal matrices and the spectral decomposition (00:09:36–00:12:59)

### Orthogonal matrices (00:09:36–00:11:09)

> [!tip] Definition (00:09:36–00:10:02)
> A square matrix $P$ is **orthogonal** if its inverse is its transpose: $P^{-1} = P^T$.

Why that's great: "computing an inverse is a bit annoying" (set up and solve a system, [[07 Matrix multiplication and inverses]]), but a transpose is "simply a matter of swapping the rows and columns" (00:09:42–00:10:02). Equivalent facts (00:10:02–00:11:09):
- $P^TP = I$ and $PP^T = I$.
- Every column has **length 1** and the columns are **pairwise orthogonal** (dot product 0). The same holds for the rows.

Check (mine): $P = \begin{pmatrix}0.6&-0.8\\0.8&0.6\end{pmatrix}$ has unit columns $(0.6, 0.8)$ and $(-0.8, 0.6)$ with dot product $-0.48 + 0.48 = 0$, and $P^TP = I$. (Those are the same $\mathbf{v}$ and $\mathbf{w}$ as Part 1.)

### Symmetric matrices (00:11:09–00:11:46)
A real square matrix is **symmetric** if mirroring across the diagonal gives the same value: $a_{ij} = a_{ji}$. "That's a big restriction of course, so this is why we get nice properties."

> [!tip] Spectral decomposition (00:11:46–00:12:59, slide 13)
> Every **real symmetric** $n \times n$ matrix is **orthogonally diagonalizable**: there is an **orthogonal** $P$ and diagonal $D$ with
> $$A = PDP^T$$
> $D$ holds the eigenvalues; the columns of $P$ are the eigenvectors, now **pairwise orthogonal** (and unit length). So $P^T$ has the eigenvectors as its **rows**, with $\mathbf{e}_i$ matched to $\lambda_i$ (00:12:37–00:12:59).

> [!warning] Transcript vs slide
> At 00:12:04–00:12:11 the transcript says "its inverse is an orthogonal matrix". The slide says $P$ itself is orthogonal, so that $P^{-1} = P^T$. I used the slide.

```python
S = np.array([[2, 1], [1, 2.]])
w, P = np.linalg.eigh(S)                 # eigh: for symmetric matrices
print(w)                                  # [1. 3.]  (ascending order)
print(np.allclose(P @ np.diag(w) @ P.T, S), np.allclose(P.T @ P, np.eye(2)))  # True True
```

---

## Part 4 — What $A$ does to a vector, step by step (00:12:59–00:18:00)

Take a symmetric $A = PDP^T$ and a vector $\mathbf{x}$. Apply the three matrices from **right to left** (00:13:05–00:16:19):

| Step | Matrix | What it does | Said in the lecture |
|---|---|---|---|
| 1 | $P^T$ | Dot products of $\mathbf{x}$ with each eigenvector: **how much $\mathbf{x}$ points along each one** | "transforms the vector into eigenvector components" (00:15:32) |
| 2 | $D$ | **Scale** component $i$ by $\lambda_i$ | "scales each of the eigenvector components according to the eigenvalue" (00:15:57) |
| 3 | $P$ | Rebuild the vector from the scaled components | "transforms the vector back into the regular coordinate system" (00:16:04) |

Compare with Part 1: steps 1 and 3 *alone* would just give $\mathbf{x}$ back. The only new thing is the scaling by $\lambda_i$ in between (00:14:03–00:15:22).

> [!tip] The pattern (00:16:19–00:17:10)
> "We express $x$ in a different coordinate system, and in this coordinate system what $A$ does to $x$ is very simple, because we simply scale every component with a single number, and then we transform it back." Three parts: a transformation into new coordinates, the real operation, and a back-transformation.

For the general $A = PDP^{-1}$ it's the same story. $P^{-1}$ just isn't as easy to read (00:17:10–00:17:52).

**Worked example (mine).** $A = \begin{pmatrix}2&1\\1&2\end{pmatrix}$ has eigenvalues $\lambda_1 = 3$ with $\mathbf{e}_1 = \tfrac1{\sqrt2}(1, 1)$, and $\lambda_2 = 1$ with $\mathbf{e}_2 = \tfrac1{\sqrt2}(1, -1)$. Take $\mathbf{x} = (1, 0)$:

1. $P^T\mathbf{x} = (\mathbf{e}_1\cdot\mathbf{x},\ \mathbf{e}_2\cdot\mathbf{x}) = \left(\tfrac1{\sqrt2}, \tfrac1{\sqrt2}\right)$
2. $D$: $\left(3\cdot\tfrac1{\sqrt2},\ 1\cdot\tfrac1{\sqrt2}\right) = \left(\tfrac3{\sqrt2}, \tfrac1{\sqrt2}\right)$
3. $P$: $\tfrac3{\sqrt2}\mathbf{e}_1 + \tfrac1{\sqrt2}\mathbf{e}_2 = \tfrac32(1,1) + \tfrac12(1,-1) = (2, 1)$

And directly: $A(1, 0) = (2, 1)$ ✓.

```python
e1 = np.array([1, 1]) / np.sqrt(2); e2 = np.array([1, -1]) / np.sqrt(2)
P = np.column_stack([e1, e2]); x = np.array([1, 0.])
c = P.T @ x                     # step 1: [0.707 0.707]
c = c * np.array([3, 1])        # step 2: [2.121 0.707]
print(P @ c, S @ x)             # step 3: [2. 1.] [2. 1.]
```

---

## Part 5 — Application 1: powers of a matrix (00:18:00–00:21:12)

Recall the "process" matrices from [[06 Eigenvectors and eigenvalues]]: a matrix $M$ moves a distribution one step forward. After $k$ steps you've multiplied by $M$ a total of $k$ times, i.e. you need $M^k$. For large $k$ it shows long-term behaviour and stability (00:18:00–00:19:04). But "computing a matrix product is relatively expensive" and doing it many times is worse (00:19:04–00:19:19).

**The trick, if $M = PDP^{-1}$ (00:19:19–00:20:44):**

$$M^k = (PDP^{-1})(PDP^{-1})\cdots(PDP^{-1}) = PD\underbrace{(P^{-1}P)}_{I}D\underbrace{(P^{-1}P)}_{I}\cdots DP^{-1} = PD^kP^{-1}$$

Each $P^{-1}$ meets the next $P$ and they cancel, using associativity ([[07 Matrix multiplication and inverses]]). Then:

> [!tip] Power of a diagonal matrix (00:20:30–00:20:49)
> $D^k$ is the diagonal matrix with every entry **raised to the power $k$**: $\operatorname{diag}(\lambda_1^k, \dots, \lambda_n^k)$. "Just $n$ numbers", instead of $n \times n$ matrix products (00:20:44–00:20:55). The cost is "almost independent of $k$" (00:19:19–00:19:27).

Example (mine): $S = \begin{pmatrix}2&1\\1&2\end{pmatrix}$ with eigenvalues 3 and 1: $S^3 = P\operatorname{diag}(27, 1)P^T = \begin{pmatrix}14&13\\13&14\end{pmatrix}$.

```python
print(np.linalg.matrix_power(S, 3))             # [[14. 13.] [13. 14.]]
print(P @ np.diag([27, 1]) @ P.T)               # same
```

> [!note] Not from the lecture: the plant matrix again
> Use the matrix from [[06 Eigenvectors and eigenvalues]] (the one with 1.5 and 0.5 seeds, so it carries the same caveat as there). Its eigenvalues are $1$, $\approx 0.741$ and $\approx -0.041$. After $k$ steps, $0.741^k$ and $(-0.041)^k$ shrink towards $0$ and only the $\lambda = 1$ part survives. So for large $k$, $M^k$'s columns all point along the steady state $(10, 5, 5)$. I checked $M^{50}$ in Python: its first column is $(0.074, 0.037, 0.037) \propto (2, 1, 1)$.

---

## Part 6 — Application 2: compressing an image (00:21:12–00:25:14)

**Setting (00:21:12–00:22:11):** the Rosetta probe sent a close-up of comet 67P across about 400 million km at 90 kilobit/s, so you want to compress the picture. "It's not a method that is used but it's a method that inspired other methods which are used like JPEG."

**Idea (00:22:11–00:23:15):**
1. A picture is an $n \times n$ matrix; each pixel is a number between 0 and 255.
2. Compute the eigendecomposition $A = PDP^{-1}$.
3. **Zero out** some diagonal entries of $D$. That's the same as deleting those entries' column of $P$ and row of $P^{-1}$. The product is still $n \times n$ but has lost information.
4. "The size of the eigenvalues ... correspond to the importance of the information": large $|\lambda|$ matter more. (Negative ones count by absolute value.)

**Slides (00:23:31–00:24:29):** the matrix has almost 750 eigenvalues.
| Eigenvalues kept | What you see |
|---|---|
| 100 | recognisable, "a lot of artifacts", poor contrast |
| 300 | "a few artifacts but much fewer", close after contrast enhancement |
| all (~750) | the full image |

Adding more progressively, "rough shapes" appear first and the artifacts fade (00:24:09–00:24:22). The same works for any data matrix: a low-resolution version with fewer dimensions (00:24:29–00:24:54).

> [!warning] The limit (00:24:54–00:25:14)
> This only works if the matrix is **square** *and* **diagonalizable**. That's why the next lecture introduces the SVD, which handles non-square matrices: [[09 Singular value decomposition]].

---

## Eigendecomposition vs spectral decomposition

| | Eigendecomposition | Spectral decomposition |
|---|---|---|
| Formula | $A = PDP^{-1}$ | $A = PDP^T$ |
| Which matrices | **diagonalizable** ones (not all) | every **real symmetric** one |
| $P$ | columns are eigenvectors; just **invertible** | columns are eigenvectors that are **orthogonal and unit length**, so $P$ is **orthogonal** |
| Getting $P^{-1}$ | solve a system (hard) | transpose (easy) |

---

> [!warning] Common slips
> - Writing $A = PDP^T$ for a matrix that **isn't symmetric**. $P^T$ equals $P^{-1}$ only when $P$ is orthogonal.
> - Putting the eigenvectors and eigenvalues in **different orders** in $P$ and $D$. Column $i$ of $P$ must match $\lambda_i$.
> - Taking the dot-product shortcut for the coefficients when the vectors are **not orthogonal unit vectors** (Part 1).
> - Reading $D^k$ as "multiply $D$ by $k$". It's each diagonal entry **to the power** $k$.
> - Applying the matrices in the **wrong order**: $P^T$ acts first, then $D$, then $P$ (right to left).
> - Thinking small eigenvalues are always negligible. They're negligible for *compression* only because they carry less of the image.
> - Assuming every square matrix can be diagonalized.

---

## Practice

**1.** Write $\mathbf{u} = (5, 5)$ as a combination of $\mathbf{v} = (0.6, 0.8)$ and $\mathbf{w} = (-0.8, 0.6)$.
> [!success]- Answer
> $\mathbf{u}\cdot\mathbf{v} = 3 + 4 = 7$ and $\mathbf{u}\cdot\mathbf{w} = -4 + 3 = -1$. So $\mathbf{u} = 7\mathbf{v} - \mathbf{w}$. Check: $(4.2, 5.6) - (-0.8, 0.6) = (5, 5)$ ✓.

**2.** Why does "the coefficient is just the dot product" need the vectors to be **orthogonal** and **unit length**?
> [!success]- Answer
> Orthogonal: the component along $\mathbf{v}$ doesn't leak into $\mathbf{w}$, so each coefficient can be found separately. Unit length: so $|\mathbf{v}| = 1$ cancels in the cosine formula. For other lengths you'd divide by $|\mathbf{v}|$ (and for non-orthogonal vectors you'd have to solve a system).

**3.** Is $P = \begin{pmatrix}0.6&-0.8\\0.8&0.6\end{pmatrix}$ orthogonal? What is $P^{-1}$?
> [!success]- Answer
> Yes. Columns have length 1 and their dot product is 0, and $P^TP = I$. $P^{-1} = P^T = \begin{pmatrix}0.6&0.8\\-0.8&0.6\end{pmatrix}$.

**4.** Predict $D^4$ for $D = \begin{pmatrix}2&0&0\\0&-1&0\\0&0&3\end{pmatrix}$.
> [!success]- Answer
> $\begin{pmatrix}16&0&0\\0&1&0\\0&0&81\end{pmatrix}$. Each diagonal entry to the 4th power ($(-1)^4 = 1$).

**5.** $A = PDP^{-1}$ with $D = \begin{pmatrix}5&0\\0&0.5\end{pmatrix}$. Write $A^3$ without multiplying $A$ by itself.
> [!success]- Answer
> $A^3 = PD^3P^{-1}$ with $D^3 = \begin{pmatrix}125&0\\0&0.125\end{pmatrix}$. (The middle $P^{-1}P$ pairs cancel.)

**6.** Spot the error: "$A = \begin{pmatrix}1&2\\0&1\end{pmatrix}$, so $A = PDP^T$ with $P$ orthogonal."
> [!success]- Answer
> $A$ isn't **symmetric** ($a_{12} = 2$ but $a_{21} = 0$), so the spectral decomposition isn't guaranteed. $P^T$ replaces $P^{-1}$ only when $P$ is orthogonal, and that's guaranteed only for real symmetric matrices.

**7.** Which of these are guaranteed a spectral decomposition? (a) $\begin{pmatrix}2&1\\1&2\end{pmatrix}$ (b) $\begin{pmatrix}1&2\\0&1\end{pmatrix}$ (c) $\begin{pmatrix}1&2\\2&1\end{pmatrix}$
> [!success]- Answer
> (a) and (c): real, square, symmetric. (b) isn't symmetric.

**8.** For $A = \begin{pmatrix}2&1\\1&2\end{pmatrix}$ with $\lambda_1 = 3$, $\mathbf{e}_1 = \tfrac1{\sqrt2}(1,1)$, $\lambda_2 = 1$, $\mathbf{e}_2 = \tfrac1{\sqrt2}(1,-1)$, run the three steps for $\mathbf{x} = (0, 1)$.
> [!success]- Answer
> 1. $P^T\mathbf{x} = (\mathbf{e}_1\cdot\mathbf{x}, \mathbf{e}_2\cdot\mathbf{x}) = (\tfrac1{\sqrt2}, -\tfrac1{\sqrt2})$.
> 2. $D$: $(\tfrac3{\sqrt2}, -\tfrac1{\sqrt2})$.
> 3. $P$: $\tfrac3{\sqrt2}\mathbf{e}_1 - \tfrac1{\sqrt2}\mathbf{e}_2 = \tfrac32(1,1) - \tfrac12(1,-1) = (1, 2)$.
> Direct: $A(0,1) = (1, 2)$ ✓.

**9.** Use the eigenvalues $3$ and $1$ to compute $A^3$ for the matrix in question 8.
> [!success]- Answer
> $A^3 = P\operatorname{diag}(27, 1)P^T = \begin{pmatrix}14&13\\13&14\end{pmatrix}$. Check: $A^2 = \begin{pmatrix}5&4\\4&5\end{pmatrix}$, and $A^3 = A^2A = \begin{pmatrix}14&13\\13&14\end{pmatrix}$ ✓.

**10.** Why is $PD^kP^{-1}$ cheaper than multiplying $M$ by itself $k$ times for a big matrix?
> [!success]- Answer
> $D^k$ only needs $n$ numbers raised to a power, and you do the two other matrix products just once, however large $k$ is. Multiplying $M$ by itself $k$ times needs $k-1$ full $n \times n$ matrix products.

**11.** In the image-compression application, what do you zero out, and what does that remove from $P$ and $P^{-1}$? Which eigenvalues do you keep?
> [!success]- Answer
> You zero out **small-$|\lambda|$** diagonal entries of $D$. That's the same as deleting the matching column of $P$ and row of $P^{-1}$. You keep the **largest** $|\lambda|$, because they carry the most important information.

**12.** Name two differences between the eigendecomposition and the spectral decomposition.
> [!success]- Answer
> The eigendecomposition $A = PDP^{-1}$ applies to diagonalizable matrices and $P$ is just invertible. The spectral decomposition $A = PDP^T$ applies to every real symmetric matrix and $P$ is orthogonal, so the inverse is a cheap transpose and the eigenvectors are orthogonal unit vectors.

---

## Next
- [[09 Singular value decomposition]]: the same idea for **non-square** matrices.
- Back to [[Analytical Foundations of Data Science/00 Progress]].
