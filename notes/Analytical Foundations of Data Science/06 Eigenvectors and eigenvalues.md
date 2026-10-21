---
topic: Analytical Foundations of Data Science (BUCI091H7), Linear algebra 2.3, eigenvectors
lecture: "~/Projects/ai-tutor/lectures/BUCI091H7/23-eigenvectors_default.txt"
---
# Eigenvectors and eigenvalues

**The question:** is there a direction in which a matrix only **stretches** a vector, without turning it?
**The answer:** yes, for many matrices. A non-zero vector $\mathbf{v}$ with $A\mathbf{v} = \lambda\mathbf{v}$ is an **eigenvector** and the number $\lambda$ is its **eigenvalue**. To find the eigenvectors for a given $\lambda$, solve the linear system $(A - \lambda I)\mathbf{x} = \mathbf{0}$ with Gauss-Jordan.

> [!tip] The one idea
> An eigenvector is a direction that $A$ **only scales**: $A\mathbf{v} = \lambda\mathbf{v}$.
> - The scaling factor $\lambda$ is the **eigenvalue**.
> - Rewrite it as $(A - \lambda I)\mathbf{v} = \mathbf{0}$ and it becomes a **system of linear equations** you already know how to solve ([[05 Gauss-Jordan elimination]]).
> - An eigenvalue of **1** means a vector that doesn't change at all: a **steady state**.

*Timestamps are `hh:mm:ss`. Builds on [[03 Matrices]] and [[05 Gauss-Jordan elimination]]. Examples were checked in Python.*

---

## Part 1 — The motivation: a plant ecosystem (00:00:40–00:04:25)

One plant, three life stages: **seed**, **young plant**, **adult plant**. Each season (00:00:55–00:01:51):

| Stage | What happens (on average) |
|---|---|
| seed | 10% grow into young plants (the rest are eaten or vanish) |
| young plant | 80% stay young, 10% become adult (the rest die). Produces a few seeds. |
| adult plant | 90% stay adult (10% die off). Produces more seeds. |

"This is obviously totally made up", and studying such processes is its own area of mathematics (00:01:44–00:01:51).

**Put it in a matrix.** Each **column** says what one stage turns into (00:02:02–00:02:42):

> [!warning] A number I had to reconstruct
> The transcript says adults make "15" seeds and young plants "five". But with those numbers the matrix has **no** eigenvalue 1, and no steady state. Only **1.5** and **0.5** seeds do, and then the steady-state vector is $(10, 5, 5)$, which matches the transcript's garbled "105.5". I've used 1.5 and 0.5. **Check the slide.**

$$A = \begin{pmatrix} 0 & 0.5 & 1.5 \\ 0.1 & 0.8 & 0 \\ 0 & 0.1 & 0.9 \end{pmatrix} \qquad \text{columns: seed, young, adult}$$

Multiply by a vector $\mathbf{x} = (\text{seeds}, \text{young}, \text{adults})$ and "we get the new distribution" next season (00:02:42–00:03:21). So $A\mathbf{x}$ is the population after one season.

**The question to shelve.** Is there a **steady state**, a distribution such that "if we apply the transition matrix, we just get back the same population again"? (00:03:21–00:04:12.) If not, the population dies off or goes to infinity, "and neither of them are scenarios that are sustainable for an ecosystem". We'll answer it at the end of the lecture.

---

## Part 2 — Definition (00:04:25–00:08:41)

Only **square** matrices ($n \times n$) have eigenvectors (00:04:25–00:04:31, 00:08:54–00:09:00).

> [!tip] Definition (00:04:25–00:04:56)
> A vector $\mathbf{v}$ is an **eigenvector** of an $n \times n$ matrix $A$ if there is a number $\lambda$ such that
> $$A\mathbf{v} = \lambda\mathbf{v}$$
> The number $\lambda$ is the **eigenvalue** of $\mathbf{v}$.

- "What happens to $\mathbf{v}$ under this matrix operation $A$ is that $\mathbf{v}$ simply gets **scaled** by some amount" (00:04:40–00:04:56).
- Every matrix has $\mathbf{0}$ as a "solution" ($A\mathbf{0} = \mathbf{0}$), "but that's the one vector we're really not interested in". Eigenvectors are the **non-zero** ones (00:04:56–00:05:09).

**Geometric meaning** (00:05:09–00:05:33, 00:07:04–00:08:41): look at all the vectors and apply $A$. An eigenvector is a **direction in which $A$ only scales**: it changes the length but not the direction. In the lecture's picture (the transformation from [[03 Matrices]]), the two yellow eigenvectors mark lines along which points are only moved **along the line**, so the resulting vectors are "either shorter or longer, but they remain on this line".

### Infinitely many eigenvectors per eigenvalue (00:05:33–00:06:56)
"In a way, the eigenvalues will be the more interesting objects." If $\mathbf{v}$ is an eigenvector for $\lambda$, then so is $t\,\mathbf{v}$ for any non-zero number $t$:

$$A(t\,\mathbf{v}) = t\,(A\mathbf{v}) = t\,(\lambda\mathbf{v}) = \lambda\,(t\,\mathbf{v})$$

So $\mathbf{v}' = t\,\mathbf{v}$ satisfies $A\mathbf{v}' = \lambda\mathbf{v}'$: "every scaling of an eigenvector is again an eigenvector."

> [!note] Not from the lecture: a quick check
> $A = \begin{pmatrix}2&1\\1&2\end{pmatrix}$, $\mathbf{v} = (1, 1)$: $A\mathbf{v} = (3, 3) = 3\,\mathbf{v}$. So $\mathbf{v}$ is an eigenvector with $\lambda = 3$. And $(2, 2)$ gives $(6, 6) = 3\,(2, 2)$: still an eigenvector for $\lambda = 3$.

### How many eigenvalues? (00:08:46–00:09:32)
An $n \times n$ matrix has **exactly $n$** eigenvalues, but:
- some may be **equal**, and then that eigenvalue has several distinct eigenvectors;
- some may be **complex numbers**. If you only look at real numbers you see fewer than $n$.

---

## Part 3 — Finding eigenvectors for a given eigenvalue (00:09:32–00:17:12)

Given an eigenvalue $\lambda$ of $A$, start from the definition and move everything to one side (00:09:38–00:11:13):

$$A\mathbf{x} = \lambda\mathbf{x} \ \Longrightarrow\ A\mathbf{x} - \lambda\mathbf{x} = \mathbf{0}$$

Now the trick: $\lambda\mathbf{x} = (\lambda I)\mathbf{x}$, where $I$ is the $n \times n$ identity matrix ([[03 Matrices]]). Then factor out $\mathbf{x}$:

$$\boxed{\ (A - \lambda I)\,\mathbf{x} = \mathbf{0}\ }$$

"$A - \lambda I$ is simply $A$ but you subtract [the eigenvalue] from the diagonal" (00:11:13–00:11:35). The result "is just a **system of linear equations**. And if we can solve it, we can find an eigenvector."

**Recipe:**
1. Subtract $\lambda$ from every **diagonal** entry of $A$.
2. Write the augmented matrix with a **zero** right-hand side.
3. Reduce with Gauss-Jordan ([[05 Gauss-Jordan elimination]]).
4. There will be a **zero row** (infinitely many solutions), so a free variable. Rename it $t$ and pick a convenient value (such as $t = 1$).

### The lecture's example (00:11:35–00:17:12)
A $3 \times 3$ matrix with eigenvalues $1$, $-2$ and $\tfrac12$ (given).

> [!note] A matrix I had to reconstruct
> The matrix itself isn't legible in the transcript. The lecture states its first two columns, $(1, 3, 0)$ and $(0, -2, 0)$ (00:16:25–00:16:40), and the three eigenvectors it finds. That fixes the third column, and I checked everything below in Python:
> $$A = \begin{pmatrix} 1 & 0 & -\tfrac12 \\ 3 & -2 & -3 \\ 0 & 0 & \tfrac12 \end{pmatrix}$$

**$\lambda = 1$** (00:12:10–00:14:08). Subtract 1 from the diagonal, reduce $(A - I \mid \mathbf{0})$ (the zero row means infinitely many solutions):
$$\left(\begin{array}{ccc|c} 1 & -1 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 0 \end{array}\right)$$
- Row 1: $x_1 = x_2$. Row 2: $x_3 = 0$. $x_2$ is free; call it $t$.
- Solutions: $(t, t, 0)$. With $t = 1$: $\mathbf{v}_1 = (1, 1, 0)$.

**$\lambda = -2$** (00:14:08–00:14:56). Subtracting $-2$ means **adding 2** to each diagonal entry:
$$\left(\begin{array}{ccc|c} 1 & 0 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 0 \end{array}\right)$$
- $x_1 = 0$, $x_3 = 0$, and $x_2$ is free.
- Solutions: $(0, t, 0)$. With $t = 1$: $\mathbf{v}_2 = (0, 1, 0)$.

**$\lambda = \tfrac12$** (00:14:56–00:15:55):
$$\left(\begin{array}{ccc|c} 1 & 0 & -1 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 0 \end{array}\right)$$
- $x_1 = x_3$, $x_2 = 0$, and $x_3$ is free.
- Solutions: $(t, 0, t)$. With $t = 1$: $\mathbf{v}_3 = (1, 0, 1)$.

### Check one (00:15:55–00:17:12)
Use the **columns** view of the product ([[03 Matrices]]) for $A\mathbf{v}_1 = A\,(1, 1, 0)$:

$$1\begin{pmatrix}1\\3\\0\end{pmatrix} + 1\begin{pmatrix}0\\-2\\0\end{pmatrix} + 0\begin{pmatrix}-\tfrac12\\-3\\\tfrac12\end{pmatrix} = \begin{pmatrix}1\\1\\0\end{pmatrix} = 1\cdot\mathbf{v}_1$$

So $\mathbf{v}_1$ is an eigenvector for eigenvalue 1. "You can do the same thing for the other two vectors."

---

## Part 4 — Finding the eigenvalues themselves (00:17:12–00:21:46)

The general method needs the **determinant** and the **characteristic polynomial**, which "we don't have time to introduce" (00:17:18–00:18:01). Instead:

### Use a library (00:17:30–00:17:56)
NumPy: set up the matrix and ask for the eigenvalues and eigenvectors. You get the eigenvalues back and "the associated eigenvectors as **columns** of this matrix that it returns."

```python
import numpy as np
w, v = np.linalg.eig(np.array([[1, 2], [0, -1]], dtype=float))
# w holds the eigenvalues; the columns of v are the eigenvectors
```

NumPy returns each eigenvector scaled to length 1, so it may look different from the ones you'd write by hand (they're multiples of each other: still eigenvectors).

### Easy cases: triangular and diagonal matrices (00:18:06–00:18:55)
If all entries **below** the diagonal are zero (or all **above**), the matrix is **triangular**, and "the eigenvalues of that matrix are simply the $n$ diagonal elements". That includes **diagonal** matrices. The identity matrix has a single eigenvalue: $1$.

Example (mine): $\begin{pmatrix}2&5\\0&3\end{pmatrix}$ has eigenvalues $2$ and $3$.

### By hand, from the definition (00:18:55–00:21:46)
For a small matrix, solve $A\mathbf{x} = \lambda\mathbf{x}$ directly. It's a linear system, but with the extra unknown $\lambda$, "so we can't solve this using Gauss-Jordan elimination, or only up to a point. At some point we'll have to be a little bit creative."

> [!note] A matrix I had to reconstruct
> $A = \begin{pmatrix}1&2\\0&-1\end{pmatrix}$. The lecture's second equation is $-x_2 = \lambda x_2$ and the eigenpairs it finds are $\lambda = -1$ with $(1, -1)$ and $\lambda = 1$ with $(1, 0)$; this matrix fits all of that (checked in Python).

The equations $A\mathbf{x} = \lambda\mathbf{x}$ are:
$$x_1 + 2x_2 = \lambda x_1 \qquad -x_2 = \lambda x_2$$

The second equation can only hold in **two cases** (00:19:37–00:19:54):

| Case | What follows | Eigenpair |
|---|---|---|
| **$\lambda = -1$** | the second equation is trivially true ($-x_2 = -x_2$). The first becomes $x_1 + 2x_2 = -x_1$, so $x_1 = -x_2$. Choose $x_1 = 1$, so $x_2 = -1$. | $\lambda = -1$, $\mathbf{v} = (1, -1)$ |
| **$x_2 = 0$** | the first becomes $x_1 = \lambda x_1$. If $x_1 = 0$ you only get the zero vector, which isn't interesting. So $x_1 \ne 0$ and $\lambda = 1$. Choose $x_1 = 1$. | $\lambda = 1$, $\mathbf{v} = (1, 0)$ |

We're done: "we have a 2 by 2 matrix up here. We have found two eigenvalues and we know that that's the maximum amount that we can get" (00:21:25–00:21:33). Check both: $A(1, -1) = (1 - 2, 1) = (-1, 1) = -1 \cdot (1, -1)$ ✓ and $A(1, 0) = (1, 0)$ ✓.

---

## Part 5 — Back to the ecosystem (00:21:46–00:23:41)

NumPy gives the process matrix three eigenvalues, and **one of them is 1** (00:22:03–00:22:28). An eigenvector for it: $(10, 5, 5)$ (the transcript's "105.5", see the warning in Part 1).

$$A\begin{pmatrix}10\\5\\5\end{pmatrix} = \begin{pmatrix}0\cdot10 + 0.5\cdot5 + 1.5\cdot5\\0.1\cdot10 + 0.8\cdot5 + 0\\0 + 0.1\cdot5 + 0.9\cdot5\end{pmatrix} = \begin{pmatrix}10\\5\\5\end{pmatrix}$$

Eigenvalue 1 means we **get the same vector back**: a **steady state**, "a stable population distribution that under this type of seasonal change doesn't change" (00:22:35–00:22:52).

- **Any multiple** is also stable (Part 2): "if we multiply this times 10 ... we again get a stable distribution" (00:22:52–00:23:14).
- **No eigenvalue 1 means no steady state.** Any population then "will either go to zero or it will go to infinity". Small caveat: it could cycle, "but let's not go into that" (00:23:14–00:23:41).

---

> [!warning] Common slips
> - Counting the **zero vector** as an eigenvector. It always satisfies the equation and is excluded.
> - Subtracting $\lambda$ from **every** entry instead of only the **diagonal**.
> - Getting the sign wrong for a negative eigenvalue: for $\lambda = -2$ you **add** 2 to the diagonal.
> - Expecting a unique eigenvector. There's always a free variable (so a whole line of them).
> - Applying eigenvalues to a **non-square** matrix. They only exist for square ones.
> - Reading the NumPy output by rows. The eigenvectors are the **columns**.
> - Forgetting the right-hand side is the **zero vector** in $(A - \lambda I)\mathbf{x} = \mathbf{0}$.

---

## Practice

**1.** Is $(1, 1)$ an eigenvector of $\begin{pmatrix}2&1\\1&2\end{pmatrix}$? If so, what is the eigenvalue?
> [!success]- Answer
> Yes. $A(1, 1) = (3, 3) = 3\,(1, 1)$, so the eigenvalue is $3$.

**2.** Why is the zero vector never counted as an eigenvector?
> [!success]- Answer
> $A\mathbf{0} = \lambda\mathbf{0}$ holds for **every** matrix and every $\lambda$, so it says nothing. Eigenvectors are the non-zero solutions.

**3.** If $\mathbf{v}$ is an eigenvector with eigenvalue $\lambda$, show that $5\mathbf{v}$ is one too.
> [!success]- Answer
> $A(5\mathbf{v}) = 5\,(A\mathbf{v}) = 5\,(\lambda\mathbf{v}) = \lambda\,(5\mathbf{v})$. Same eigenvalue $\lambda$. This is why each eigenvalue has infinitely many eigenvectors.

**4.** Find an eigenvector of $A = \begin{pmatrix}3&1\\0&2\end{pmatrix}$ for $\lambda = 2$.
> [!success]- Answer
> Subtract 2 from the diagonal: $A - 2I = \begin{pmatrix}1&1\\0&0\end{pmatrix}$. So $x_1 + x_2 = 0$, i.e. $x_1 = -x_2$. With $x_2 = 1$: $\mathbf{v} = (-1, 1)$. Check: $A(-1, 1) = (-2, 2) = 2\,(-1, 1)$ ✓.

**5.** What are the eigenvalues of $\begin{pmatrix}2&5\\0&3\end{pmatrix}$? Of the $3 \times 3$ identity matrix?
> [!success]- Answer
> $2$ and $3$ (the diagonal of a triangular matrix). The identity matrix has the single eigenvalue $1$.

**6.** For $A = \begin{pmatrix}1&2\\0&-1\end{pmatrix}$, find the eigenvectors for $\lambda = -1$ and $\lambda = 1$ using the equations $x_1 + 2x_2 = \lambda x_1$, $-x_2 = \lambda x_2$.
> [!success]- Answer
> $\lambda = -1$: the second equation is trivially true, the first gives $x_1 = -x_2$, so $(1, -1)$. $\lambda = 1$: the second equation forces $x_2 = 0$, so $(1, 0)$.

**7.** For $\lambda = 2$, write the system you'd solve to find an eigenvector of a $3 \times 3$ matrix $A$. What will the right-hand side be?
> [!success]- Answer
> $(A - 2I)\mathbf{x} = \mathbf{0}$: subtract 2 from each diagonal entry of $A$. The right-hand side is the **zero vector**, so the augmented matrix has a column of zeros.

**8.** In the lecture's $\lambda = -2$ case, what changes in the diagonal of $A$ and why?
> [!success]- Answer
> Subtracting $-2$ means **adding 2** to each diagonal entry ($A - (-2)I = A + 2I$).

**9.** How many eigenvalues does a $3 \times 3$ matrix have, and why might you see fewer?
> [!success]- Answer
> Exactly 3 (counting repeats). You may see fewer distinct real ones because some may be equal, or complex numbers.

**10.** What does it mean if a transition matrix has eigenvalue 1? And if it doesn't?
> [!success]- Answer
> It means there's a steady state: an eigenvector with $A\mathbf{x} = \mathbf{x}$, a distribution that doesn't change. With no eigenvalue 1, any population goes to zero or grows without bound (ignoring cycles).

**11.** NumPy returns `w, v = np.linalg.eig(A)`. Where are the eigenvectors?
> [!success]- Answer
> In the **columns** of `v`. Column $i$ goes with eigenvalue `w[i]`.

---

## Next
- Back to [[Analytical Foundations of Data Science/00 Progress]].
