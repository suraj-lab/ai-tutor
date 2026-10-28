# Analytical Foundations of Data Science (BUCI091H7), progress log

**Lectures:** `~/ai-tutor/lectures/BUCI091H7/` (linear algebra part; transcripts beside the videos)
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
| 11 | [[11 Logic]] | 4.1: propositions, $\wedge \vee \neg \to \oplus$, truth tables, the pancake system | ✅ | ❌ not started |
| 12 | [[12 Boolean algebra]] | 4.2: the laws, De Morgan, simplifying, systems, DNF | ✅ | ❌ not started |
| 13 | [[13 Logic teaching prep]] | plan for the topic 4 session: prerequisites, dependency graph, 12-question probe, 27-step arc | ✅ prepared | ❌ not started |

## Things to check against the slides
- **[[06 Eigenvectors and eigenvalues]]:** the transcript says 15 and 5 seeds, but only 1.5 and 0.5 give a steady state (an eigenvalue 1). I used 1.5 and 0.5.
- **[[06 Eigenvectors and eigenvalues]]:** the two matrices in the worked examples are reconstructed from the columns and eigenvectors the lecturer states.
- **[[04 Systems of linear equations]]:** the butter stock in the baking problem and the 4-variable example's equations aren't in the transcript. The 4-variable system in the note is mine, built to give the lecture's answer.
- **[[05 Gauss-Jordan elimination]]:** the coefficients of the first row in the worked example, and the matrices A–F for echelon form, are mine (same patterns as the lecture).
- **[[07 Matrix multiplication and inverses]]:** $R$ and $F$ are from slide 4; the combined matrix $FR$ is derived, not on a slide I saw. The inverse example's steps are redone from the lecturer's stated operations.
- **[[08 Eigendecomposition]]:** no numeric diagonalization in the lecture; the numbers are mine. The plant-matrix power example uses the matrix reconstructed in note 06.
- **[[09 Singular value decomposition]]:** slide 9 prints $\sigma_2 = 0.81$, true value $0.802$. The lecture says "$v$ is the left singular vector" at 00:02:50 (it's the right one) and "positive" eigenvalues of the Gram matrix (non-negative).
- **Week 3 PDF slides** aren't in the project; if you have them, put them beside the videos.
- **[[11 Logic]]:** the eight-row pancake truth table is recomputed in the note and checked in Python; the lecture's slide table is never shown legibly in the audio, so the row order follows the lecturer's stated pattern ($H$ alternating, $BP$ in twos, $PF$ in fours).
- **[[12 Boolean algebra]]:** the audio loses the symbols in both worked examples, so the two starting formulas are reconstructed from the lecturer's steps and verified by brute force — `¬(¬(X ∨ ¬Y) ∨ ¬(Y ∨ X)) = X`, and the 4.2 example `¬(¬(a → b) ∨ ¬(a ∧ ¬b)) = 0`. The algebra chains in Parts 5 and 7 are mine, matching the lecture's stated end points. Worth confirming against the slides.
- **[[12 Boolean algebra]]:** the lecturer's 00:23:30–00:27:12 narration swaps which literal is factored out and which side of the substitution is negated; my written chain reaches the lecture's own final formula, checked on all 8 rows.

## Weak spots so far (from the SLEs sessions)
- Writing answers with labels: "x = 7, y = 3".
- Chaining the 6 substitution steps without help.
- The dot product: not started.

## Weak spots to watch in topic 4
- **A false premise makes an implication true.** Not practised yet; practice 5, 9 and 12 of [[11 Logic]] test exactly this.
- **De Morgan without flipping the operator.** The single most likely error in [[12 Boolean algebra]].
- **Filling an implication column by hand.** Use the lecturer's rule: mark every row where the left side is false as 1, then check only the rest.
- **Reading $\vee$ as exclusive.** Same confusion as `and`/`or` in Python, which is already logged in [[Principles of Programming/00 Progress]].

## Next session
**Topic 4 (Logic) is transcribed and noted: 11, 12, and 13 is the session plan.** [[13 Logic teaching prep]] opens with a 12-question probe — run that before teaching anything, because the probe decides how much of [[11 Logic]] Part 1 can be skipped. Then Session A (steps 1–13) and Session B (steps 14–27).
1. Start with the probe (section 3 of note 13). Watch P1 and P4 in particular: Python precedence, and vacuous truth.
2. Then Session A, then the 13-question Practice in [[11 Logic]].
3. Then Session B, then the 13-question Practice in [[12 Boolean algebra]]. Don't start B's steps 20–22 unless the pancake table was clean.
4. The place to spend real effort is the **equivalence habit** — prove De Morgan once by truth table, and prove absorption once by cases.

**Week 3 (new):** run [[10 Week 3 teaching prep]]. Start with the probe. The dot product, matrix-times-vector, Gauss-Jordan and eigenvectors are all still ❌ in practice, and week 3 builds on them.

**Week 1–2 catch-up (from before):**
1. Warm-up from [[SLEs/00 Progress]]: one try-pairs table, answer with labels.
2. Start the dot product: [[01 Vectors]] Part 8 and practice 6, then [[02 Vectors and geometry]] Part 6.
3. Elimination and the three cases: [[04 Systems of linear equations]] Part 4, practice 3–5.
4. Then [[05 Gauss-Jordan elimination]] (the same algorithm, shorter notation).
