# Analytical Foundations of Data Science (BUCI091H7), progress log

**Lectures:** `~/Projects/ai-tutor/lectures/BUCI091H7/` (linear algebra part; transcripts beside the videos)
**Slides:** only `11-vectors.pdf` is in the project, and its minus signs are lost in the text. The transcripts are the source. For week 3 I also read the key slides from video frames.
**How the notes work:** each lecture note has the lecture's timestamps, worked examples, common slips, and practice questions with a click-to-reveal answer. Where a transcript was garbled, the note says what I reconstructed and checked.
**Earlier tutoring on the same lectures:** [[SLEs/00 Progress]] (the algebra prerequisites for 2.1).

## Lecture notes
| # | Note | Lecture | Notes written | Practised with the tutor |
|---|---|---|---|---|
| 01 | [[01 Vectors]] | 1.1: vector operations, dot product | ✅ | ❌ dot product not started |
| 02 | [[02 Vectors and geometry]] | 1.2: arrows, length, angles, dot product meaning | ✅ | ❌ not started |
| 03 | [[03 Matrices]] | 1.3: matrix operations, matrix times vector | ✅ | ❌ not started |
| 04 | [[04 Systems of linear equations]] | 2.1: linear equations, three cases, back substitution | ✅ | 🟡 the prerequisite algebra and substitution were practised in [[SLEs/00 Progress]] |
| 05 | [[05 Gauss-Jordan elimination]] | 2.2: augmented matrices, echelon forms | ✅ | ❌ not started |
| 06 | [[06 Eigenvectors and eigenvalues]] | 2.3: definition, $(A - \lambda I)\mathbf{x} = \mathbf{0}$ | ✅ | ❌ not started |
| 07 | [[07 Matrix multiplication and inverses]] | 3.1: matrix product, transpose, inverse, $(A \mid I)$ | ✅ | ❌ not started |
| 08 | [[08 Eigendecomposition]] | 3.2: decomposing a vector, $A = PDP^{-1}$, spectral, powers, compression | ✅ | ❌ not started |
| 09 | [[09 Singular value decomposition]] | 3.3: singular vectors, Gram matrix, $A = U\Sigma V^T$, PCA | ✅ | ❌ not started |
| 10 | [[10 Week 3 teaching prep]] | plan for the week 3 session: probe, dependency graph, 22-step arc | ✅ prepared | ❌ not started |

## Things to check against the slides
- **[[06 Eigenvectors and eigenvalues]]:** the transcript says 15 and 5 seeds, but only 1.5 and 0.5 give a steady state (an eigenvalue 1). I used 1.5 and 0.5.
- **[[06 Eigenvectors and eigenvalues]]:** the two matrices in the worked examples are reconstructed from the columns and eigenvectors the lecturer states.
- **[[04 Systems of linear equations]]:** the butter stock in the baking problem and the 4-variable example's equations aren't in the transcript. The 4-variable system in the note is mine, built to give the lecture's answer.
- **[[05 Gauss-Jordan elimination]]:** the coefficients of the first row in the worked example, and the matrices A–F for echelon form, are mine (same patterns as the lecture).
- **[[07 Matrix multiplication and inverses]]:** $R$ and $F$ are from slide 4; the combined matrix $FR$ is derived, not on a slide I saw. The inverse example's steps are redone from the lecturer's stated operations.
- **[[08 Eigendecomposition]]:** no numeric diagonalization in the lecture; the numbers are mine. The plant-matrix power example uses the matrix reconstructed in note 06.
- **[[09 Singular value decomposition]]:** slide 9 prints $\sigma_2 = 0.81$, true value $0.802$. The lecture says "$v$ is the left singular vector" at 00:02:50 (it's the right one) and "positive" eigenvalues of the Gram matrix (non-negative).
- **Week 3 PDF slides** aren't in the project; if you have them, put them beside the videos.

## Weak spots so far (from the SLEs sessions)
- Writing answers with labels: "x = 7, y = 3".
- Chaining the 6 substitution steps without help.
- The dot product: not started.

## Next session
**Week 3 (new):** run [[10 Week 3 teaching prep]]. Start with the probe. The dot product, matrix-times-vector, Gauss-Jordan and eigenvectors are all still ❌ in practice, and week 3 builds on them.

**Week 1–2 catch-up (from before):**
1. Warm-up from [[SLEs/00 Progress]]: one try-pairs table, answer with labels.
2. Start the dot product: [[01 Vectors]] Part 8 and practice 6, then [[02 Vectors and geometry]] Part 6.
3. Elimination and the three cases: [[04 Systems of linear equations]] Part 4, practice 3–5.
4. Then [[05 Gauss-Jordan elimination]] (the same algorithm, shorter notation).
