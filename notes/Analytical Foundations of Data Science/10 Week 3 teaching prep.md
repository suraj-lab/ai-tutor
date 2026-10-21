---
topic: Analytical Foundations of Data Science (BUCI091H7), Linear algebra week 3 (3.1 to 3.3), teaching session prep
lecture: "~/Projects/ai-tutor/lectures/BUCI091H7/ (31-matrixmult, 32-eigendecomp, 33-svd)"
---
# Week 3: teaching session prep

**What this is:** a ready-to-run plan for `/skill:teach` on week 3, built from the three lecture notes. It follows the tutor's three phases (probe, plan, teach). Nothing here has been taught yet.

**Start the session with:** `/skill:teach — week 3 of BUCI091H7: matrix multiplication and inverses, eigendecomposition, SVD. Use "10 Week 3 teaching prep" as the plan.`

| Lecture | Note | Length | Core claim |
|---|---|---|---|
| 3.1 matrix multiplication and inverses | [[07 Matrix multiplication and inverses]] | 37 min | $(AB)_{ij}$ = row · column; $A^{-1}$ undoes $A$; find it with $(A \mid I)$ |
| 3.2 eigendecomposition | [[08 Eigendecomposition]] | 25 min | $A = PDP^{-1}$: change coordinates, scale, change back |
| 3.3 SVD | [[09 Singular value decomposition]] | 28 min | $A = U\Sigma V^T$ for **any** $m \times n$ matrix |

---

## 1. Where you stand (from [[Analytical Foundations of Data Science/00 Progress]])

Week 3 stands on weeks 1 and 2, and the progress log has gaps exactly where it leans hardest:

| Prerequisite | Needed for | Status in Progress |
|---|---|---|
| Dot product ([[01 Vectors]] Part 8, [[02 Vectors and geometry]] Part 6) | every entry of a matrix product; decomposing a vector (3.2) | ❌ not started |
| Matrix times vector, columns view ([[03 Matrices]]) | composing matrices; the three-step view (3.2) | ❌ not started |
| Gauss-Jordan ([[05 Gauss-Jordan elimination]]) | computing an inverse (3.1) | ❌ not started |
| Eigenvectors, $(A-\lambda I)\mathbf{x} = \mathbf{0}$ ([[06 Eigenvectors and eigenvalues]]) | all of 3.2 and 3.3 | ❌ not started |
| Systems of equations ([[04 Systems of linear equations]]) | invertible ⇒ unique solution | 🟡 algebra prerequisites only |
| Writing answers with labels ("x = 7, y = 3") | everything | weak spot |

> [!warning] Plan for this
> Don't assume any of the ❌ rows. The **probe** (section 3) decides which of them need a short gap-fill *before* each step. The dot product is the most important: the matrix product *is* repeated dot products, and the 3.2 decomposition is a dot-product formula.

---

## 2. The plan: a dependency graph

Grey = from weeks 1 and 2. Everything else is week 3. Each arrow means "you need this to understand that".

```mermaid
graph TD
    classDef pre fill:#eee,stroke:#999,color:#333;
    DOT[Dot product]:::pre
    LEN[Length, unit vector, orthogonal]:::pre
    MV[Matrix times vector, columns view]:::pre
    GJ[Gauss-Jordan on augmented matrix]:::pre
    SLE[Linear systems: 0, 1 or infinitely many solutions]:::pre
    EIG[Eigenvector A v = lambda v]:::pre

    T[Transpose and row vectors]
    MM[Matrix product: row dot column, shapes]
    PROP[Properties and non-commutativity]
    COMP[Product = apply B then A in one step]
    INV[Inverse: A inverse undoes A]
    UNQ[Invertible gives a unique solution for any b]
    INVC[Compute inverse: reduce A augmented with I]

    DEC[Decompose a vector along orthonormal vectors]
    ORTH[Orthogonal matrix: inverse is transpose]
    DIAG[Diagonalizable: A = P D P inverse]
    SPEC[Symmetric: spectral decomposition A = P D P transpose]
    THREE[Three steps: change coordinates, scale, change back]
    POW[Powers: A to the k = P D to the k P inverse]
    COMPR1[Compression by dropping small eigenvalues]

    GRAM[Gram matrix A transpose A]
    SV[Singular vector pairs and singular values]
    SVD[SVD: A = U Sigma V transpose]
    RANK1[Sum of rank-1 terms weighted by sigma]
    COMPR2[Compression by dropping small singular values]
    PCA[PCA: rows of V transpose are principal directions]

    DOT --> MM
    MV --> MM
    T --> MM
    MM --> PROP
    PROP --> COMP
    MM --> INV
    SLE --> UNQ
    INV --> UNQ
    INV --> INVC
    GJ --> INVC

    DOT --> DEC
    LEN --> DEC
    DEC --> ORTH
    T --> ORTH
    INV --> ORTH
    EIG --> DIAG
    INV --> DIAG
    COMP --> DIAG
    ORTH --> SPEC
    DIAG --> SPEC
    SPEC --> THREE
    DEC --> THREE
    DIAG --> POW
    THREE --> COMPR1

    T --> GRAM
    MM --> GRAM
    SPEC --> GRAM
    EIG --> SV
    GRAM --> SV
    SV --> SVD
    ORTH --> SVD
    SVD --> RANK1
    RANK1 --> COMPR2
    COMPR1 --> COMPR2
    SVD --> PCA
```

---

## 3. Probe: graded questions (use the `quiz` tool)

Binary-search the edge: each prerequisite has an easy question and a harder one. If the easy one is wrong, don't ask the hard one; mark that prerequisite for a gap-fill. Don't correct during probing.

**P1 · Matrix times vector (easy).** What is $\begin{pmatrix}1&2\\3&4\end{pmatrix}\begin{pmatrix}1\\1\end{pmatrix}$?
- A. $(3, 7)$ ✅  B. $(4, 6)$  C. $(1, 4)$  D. not defined
> [!success]- Why / what a wrong answer reveals
> Each row dotted with $(1,1)$: $1+2$, $3+4$. **B** means adding the columns' entries (treating rows as columns); **C** is entry-by-entry multiplication.

**P2 · Columns view (harder).** $A\begin{pmatrix}0\\1\end{pmatrix}$ equals…
- A. the first row of $A$  B. the second row of $A$  C. the first column of $A$  D. the second column of $A$ ✅
> [!success]- Why
> Multiplying by $(0, 1)$ picks 0 × column 1 + 1 × column 2. If wrong, redo [[03 Matrices]] "columns view" first. It's the idea 3.2 relies on.

**P3 · Dot product.** $(1, 2, 3)\cdot(4, -5, 6) = $
- A. $32$  B. $12$ ✅  C. $(4, -10, 18)$  D. $-12$
> [!success]- Why
> $4 - 10 + 18 = 12$. **C** is the entry-by-entry products without the sum. **A** drops a minus sign.

**P4 · Unit vectors and orthogonality.** Which pair is orthogonal **and** made of unit vectors?
- A. $(1, 1)$ and $(1, -1)$  B. $(0.6, 0.8)$ and $(-0.8, 0.6)$ ✅  C. $(1, 0)$ and $(1, 1)$  D. $(0.6, 0.8)$ and $(0.8, 0.6)$
> [!success]- Why
> B: lengths $1$ and $1$, dot product $-0.48 + 0.48 = 0$. A is orthogonal but each has length $\sqrt2$. C isn't orthogonal. D: dot product $0.96$.

**P5 · Gauss-Jordan row operation.** To clear the $3$ under the pivot in $\begin{pmatrix}1&2\\3&7\end{pmatrix}$ (with an identity attached on the right), the operation is…
- A. $R_2 \to R_2 - 3R_1$ on the whole row, right side included ✅  B. $R_2 \to R_2 - 3R_1$ on the left half only  C. $R_1 \to R_1 - 3R_2$  D. $R_2 \to 3R_2$
> [!success]- Why
> **B** is the classic slip: every operation must hit the whole augmented row. This is exactly the inverse algorithm's hinge.

**P6 · Systems.** A system of linear equations can have…
- A. exactly one solution only  B. no solution or exactly one  C. no solution, exactly one, or infinitely many ✅  D. at most two
> [!success]- Why
> From [[04 Systems of linear equations]]. "Invertible ⇒ exactly one for every $\mathbf{b}$" only makes sense if you know the other cases.

**P7 · Eigenvectors (easy).** $A = \begin{pmatrix}2&0\\0&3\end{pmatrix}$. Which is an eigenvector, and with what eigenvalue?
- A. $(1, 1)$ with $\lambda = 5$  B. $(0, 1)$ with $\lambda = 3$ ✅  C. $(0, 1)$ with $\lambda = 2$  D. $(1, 0)$ with $\lambda = 3$
> [!success]- Why
> $A(0,1) = (0,3) = 3\,(0,1)$. A confuses sum with scaling. C and D swap the diagonal entries.

**P8 · Eigenvectors (harder).** To find the eigenvectors for $\lambda = 4$ you solve…
- A. $A\mathbf{x} = 4$  B. $(A - 4)\mathbf{x} = \mathbf{0}$  C. $(A - 4I)\mathbf{x} = \mathbf{0}$ ✅  D. $(A + 4I)\mathbf{x} = \mathbf{0}$
> [!success]- Why
> $A\mathbf{x} = \lambda\mathbf{x}$ moved to one side, with $\lambda\mathbf{x} = (\lambda I)\mathbf{x}$. B subtracts a number from a matrix, D has the wrong sign.

**P9 · Symmetric.** Which matrix is symmetric?
- A. $\begin{pmatrix}1&2\\3&1\end{pmatrix}$  B. $\begin{pmatrix}1&2\\0&1\end{pmatrix}$  C. $\begin{pmatrix}1&2\\2&5\end{pmatrix}$ ✅  D. $\begin{pmatrix}0&1\\-1&0\end{pmatrix}$
> [!success]- Why
> $a_{ij} = a_{ji}$. In D, $a_{12} = 1$ but $a_{21} = -1$ (that's *anti*-symmetric).

**P10 · Shapes.** $A$ is $2 \times 3$ and $B$ is $3 \times 5$. What's $AB$?
- A. $2 \times 5$ ✅  B. $3 \times 3$  C. $5 \times 2$  D. not defined
> [!success]- Why
> Inner dimensions match ($3 = 3$); the result takes the rows of $A$ and columns of $B$. This is new for 3.1, so it's a probe of intuition, not a test: a wrong answer just tells you where to start.

**What to do with the results**
| Result | Action |
|---|---|
| P3 or P4 wrong | 10-minute dot-product gap-fill ([[01 Vectors]] Part 8, [[02 Vectors and geometry]] Part 6) **before** Step 3 |
| P1 or P2 wrong | gap-fill the columns view ([[03 Matrices]]) **before** Step 3 |
| P5 wrong | gap-fill Gauss-Jordan ([[05 Gauss-Jordan elimination]]) **before** Step 8 |
| P7 or P8 wrong | gap-fill eigenvectors ([[06 Eigenvectors and eigenvalues]]) **before** Session B |
| P6 wrong | brief recap of the three cases **before** Step 7 |
| P9 wrong | teach "symmetric" when it first appears (Step 13) |

---

## 4. Teach: the arc, one step at a time

Rules from [[Analytical Foundations of Data Science/00 Progress]] and the learning philosophy: **concrete example first**, one step per message, split expressions into parts, cite the lecture timestamp, mark anything not in the lecture, short chat messages (depth goes in the notes), practise first and check after.

### Session A: 3.1 matrix multiplication and inverses ([[07 Matrix multiplication and inverses]])

| # | Step | Concrete example first | The one move | Check (ask, then reveal) | Source |
|---|---|---|---|---|---|
| 1 | Why a matrix product? | $\mathbf{a} = (2,3)$, $R$ then $F$ | two matrix-vector products vs one | "In what order do $R$ and $F$ sit in the combined matrix?" ($FR$) | 00:00:44–00:02:53 |
| 2 | Transpose and shapes | the $2 \times 3$ matrix and its $3 \times 2$ transpose | rows ↔ columns; $(A^T)^T = A$ | "What is the transpose of a $4 \times 3$ matrix, in size?" | 00:03:09–00:06:19 |
| 3 | The definition | one entry of $C$ by hand | $c_{ij}$ = row $i$ · column $j$; inner dimensions match | compute $c_{21}$ for the lecture example ($-7$) | 00:06:19–00:12:05 |
| 4 | The grid layout and a full product | lecture example A ($3\times4$ times $4\times3$) | draw $A$, $B$ above, $C$ in the gap | learner does a $2 \times 2$ times $2 \times 2$ on paper | 00:12:12–00:15:31 |
| 5 | Properties and non-commutativity | $X$ and $Y$ from the slide | $AB \ne BA$, even for square matrices | "Is $AB$ defined? Is $BA$?" for a $2\times3$ and a $3\times 4$ | 00:15:35–00:17:39 |
| 6 | The inverse idea | rotation 30° vs the squash | $A^{-1}$ undoes $A$; squash can't be undone | "Why does the squash have no inverse?" | 00:17:39–00:23:52 |
| 7 | Use it: solve and uniqueness | $\begin{pmatrix}2&1\\5&3\end{pmatrix}\mathbf{x} = (1,2)$ | $\mathbf{x} = A^{-1}\mathbf{b}$; unique for every $\mathbf{b}$; $A\mathbf{x}=\mathbf{0}$ gives only $\mathbf{0}$ | "$AB = C$: which side does $A^{-1}$ go on?" | 00:18:55–00:19:57, 00:23:53–00:25:45 |
| 8 | Computing: 2×2 formula, then $(A \mid I)$ | $\begin{pmatrix}1&2\\3&7\end{pmatrix}$, then the lecture's $3\times3$ | solve all $n$ systems at once; left becomes $I$ ⇒ right is $A^{-1}$ | learner inverts a small matrix; what does a zero row mean? | 00:26:05–00:36:47 |

### Session B: 3.2 eigendecomposition ([[08 Eigendecomposition]])

| # | Step | Concrete example first | The one move | Check | Source |
|---|---|---|---|---|---|
| 9 | Decompose a vector | $\mathbf{u} = (5,5)$ along $(0.6,0.8)$ and $(-0.8,0.6)$ | coefficients are dot products, **because** orthonormal | "What breaks if the vectors aren't orthogonal?" | 00:00:55–00:07:23 |
| 10 | The shape $A = PDP^{-1}$ | $2\times2$ with eigenvalues 3 and 1 | columns of $P$ are eigenvectors, $D$ holds the eigenvalues | "Which entry of $D$ matches column 2 of $P$?" | 00:07:32–00:09:29 |
| 11 | Orthogonal matrices | $P = \begin{pmatrix}0.6&-0.8\\0.8&0.6\end{pmatrix}$, check $P^TP = I$ | $P^{-1} = P^T$ | "Is $\begin{pmatrix}1&1\\0&1\end{pmatrix}$ orthogonal? Why not?" | 00:09:36–00:11:09 |
| 12 | Symmetric ⇒ spectral | $\begin{pmatrix}2&1\\1&2\end{pmatrix}$ | real symmetric ⇒ $A = PDP^T$ | "Which of these are symmetric?" (practice Q7) | 00:11:09–00:12:59 |
| 13 | The three steps | $\mathbf{x} = (1, 0)$ through $P^T$, $D$, $P$ → $(2,1)$ | change coordinates, scale, change back | learner does $\mathbf{x} = (0,1)$ (practice Q8) | 00:12:59–00:18:00 |
| 14 | Powers | $S^3 = P\operatorname{diag}(27,1)P^T$ | $PDP^{-1}$ cancels in the middle | "What is $D^4$?" | 00:18:00–00:21:12 |
| 15 | Compression (eigen) | Rosetta pictures (100 vs 300 eigenvalues) | keep largest $\lvert\lambda\rvert$; needs square + diagonalizable | "Why can't this handle a non-square image?" | 00:21:12–00:25:14 |

### Session C: 3.3 SVD ([[09 Singular value decomposition]])

| # | Step | Concrete example first | The one move | Check | Source |
|---|---|---|---|---|---|
| 16 | Why eigenvectors fail for non-square | a $3\times4$ matrix: input has 4 entries, output 3 | vector **pairs** $(\mathbf{u},\mathbf{v})$ with $A\mathbf{v}=\sigma\mathbf{u}$, $A^T\mathbf{u}=\sigma\mathbf{v}$ | "Which of $\mathbf{u}$, $\mathbf{v}$ has $m$ entries? Which is 'left'?" | 00:00:39–00:04:13 |
| 17 | Gram matrix and $\sigma = \sqrt{\lambda}$ | the dog/snack matrix and its $4\times4$ Gram matrix | $A^TA$ is square and symmetric; $\sigma_i = \sqrt{\lambda_i(A^TA)}$ | "What does entry (bone, ice cream) $= 2$ count?" | 00:04:13–00:08:47 |
| 18 | $A = U\Sigma V^T$ and the shapes | dog matrix: $3\times3$, $3\times4$, $4\times4$ | $U$, $V$ orthogonal; $\Sigma$ rectangular diagonal | "For a $5\times3$ matrix, what are the three shapes?" | 00:08:47–00:10:39 |
| 19 | Where the pairs live | derive $AV = U\Sigma$ | columns of $V$ and $U$ are the pairs | "Where are the right singular vectors: rows of $V$ or of $V^T$?" | 00:10:39–00:14:12 |
| 20 | Sum of rank-1 terms | the three matrices from the dog example | $A = \sum\sigma_i\mathbf{u}_i\mathbf{v}_i^T$; big $\sigma$ ⇒ big influence | "How big is each term? How many terms?" | 00:14:56–00:19:36 |
| 21 | Computing it | $A = \begin{pmatrix}2&0\\0&1\\0&0\end{pmatrix}$ | Gram → eigen → $\sigma$, $V$ → $\mathbf{u}_i = A\mathbf{v}_i/\sigma_i$ | learner does a $2\times2$ version | 00:19:36–00:21:42 |
| 22 | Compression and PCA | Rosetta (20 / 100 values), the 100×2 cloud | few singular values suffice; rows of $V^T$ = principal directions | "What does row 1 of $V^T$ represent?" | 00:21:42–00:27:40 |

After each session: run the matching **Practice** section from the lecture note (learner first, then reveal), and update [[Analytical Foundations of Data Science/00 Progress]].

---

## 5. Where this will probably go wrong

| Trap | Where | What to do |
|---|---|---|
| Entry-by-entry multiplication | Step 3 | draw the grid; make "row with column" physical |
| Wrong order of $R$, $F$ | Step 1 | work $(2,3)$ through both orders; they differ |
| $A^{-1}$ on the wrong side | Step 7 | write the line-by-line cancellation |
| Applying a row operation to only half the augmented matrix | Step 8 | say "the whole row, always" |
| $P^T$ vs $P^{-1}$ | Steps 11–12 | only equal when $P$ is **orthogonal** |
| Order of the three steps ($P^T$ first, right to left) | Step 13 | write it as $P(D(P^T\mathbf{x}))$ and name the inner part first |
| Left vs right singular vector, and "rows of $V$" vs "rows of $V^T$" | Steps 16, 19 | table of shapes; $\mathbf{v}$ has $n$ entries, it is a *column* of $V$ |
| Forgetting the square root | Step 17 | one numeric example: eigenvalue 9 ⇒ $\sigma = 3$ |
| Expecting every column of $U$ and $V$ to have a $\sigma$ | Steps 18–19 | the dog example: the "bad food" column of $V$ is unpaired |

### Slips in the lectures to point out (so the learner isn't confused by the video)
- **3.3, 00:02:50:** "$v$ is the left singular vector". Wrong; $\mathbf{u}$ is left, $\mathbf{v}$ is right.
- **3.3, 00:04:25:** "$n \times n$" where he means $m \times n$.
- **3.3, 00:05:00:** Gram matrices have "positive" eigenvalues. They're non-negative (the dog example has a zero).
- **3.3, slide 9:** $\sigma_2$ shown as $0.81$; it's $0.80$.
- **3.2, 00:12:04:** "its inverse is orthogonal". The slide says $P$ is orthogonal.
- **3.2, 00:08:31:** eigendecomposition called "a special case" of diagonalizable. In standard usage they're the same statement. *(Not from the lecture.)*

---

## 6. Visuals to generate during the session

Per the tutor design: write each with the `diagram` subagent, then verify with `diagram-check` before showing. Not generated yet.

| # | Diagram | For step |
|---|---|---|
| 1 | The grid: $A$ on the left, $B$ above, $C$ between, with one row and one column highlighted and the dimensions labelled | 3–4 |
| 2 | Flow: $\mathbf{a} \to R \to F \to \mathbf{a}''$ beside $\mathbf{a} \to FR \to \mathbf{a}''$ | 1 |
| 3 | A 30° rotation (invertible) next to the squash onto the 45° line (not invertible) | 6 |
| 4 | $\mathbf{u}$ decomposed along orthonormal $\mathbf{v}$, $\mathbf{w}$ (the rectangle) | 9 |
| 5 | The three steps for $A = PDP^T$: the unit circle in eigen-coordinates scaled by $\lambda_1$, $\lambda_2$ | 13 |
| 6 | Block diagram: $A_{m\times n} = U_{m\times m}\,\Sigma_{m\times n}\,V^T_{n\times n}$, with the paired columns shaded and the extra columns grey | 18–19 |
| 7 | Rank-1 sum: three coloured $3\times4$ matrices adding up to $A$ | 20 |

---

## 7. Analogies that fit your "physics welcome" preference

*(None of these are from the lecture; use after the maths is clear.)*
- **Change of coordinates:** $P^{-1}$/$P^T$ and $P$ are like switching to a rotated frame, doing the physics where it's simple, and switching back.
- **Spectral decomposition:** the principal axes of a symmetric object, like the axes of the inertia tensor of a rigid body, along which the effect is pure scaling. (Only for symmetric matrices.)
- **SVD:** any linear map = a rotation, then a stretch along perpendicular axes, then a (maybe dimension-changing) rotation. $\sigma_i$ are the stretch factors.

---

## 8. Open items to check against the slides

- 3.1: the lecturer's matrices $R$ and $F$ were read from slide 4; the product $FR$ isn't written on a slide in the part I looked at. I derived it.
- 3.1: only the final form of each step of the inverse example is on the slides I extracted. I redid the steps with the lecturer's stated operations (00:35:27–00:36:22).
- 3.2: the lecture has no numerical example of a diagonalization. The numbers in the note are mine.
- 3.3: the second singular value on slide 9 ($0.81$ vs true $0.802$).
- All the PDF slides for week 3 are missing from the project (only `11-vectors.pdf` is there). If you have them, drop them next to the videos and I'll cross-check.

## Next
- Start with the probe in section 3, then Session A.
- Back to [[Analytical Foundations of Data Science/00 Progress]].
