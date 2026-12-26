# Analytical Foundations of Data Science (BUCI091H7), progress log

**Lectures:** `~/ai-tutor/lectures/BUCI091H7/` (linear algebra, logic, number representation and, from week 6, statistics; transcripts beside the videos)
**Slides:** only `11-vectors.pdf` is in the project, and its minus signs are lost in the text. The transcripts are the source. For week 3 I also read the key slides from video frames.
**How the notes work:** each lecture note has the lecture's timestamps, worked examples, common slips, and practice questions with a click-to-reveal answer. Where a transcript was garbled, the note says what I reconstructed and checked.
**Earlier tutoring on the same lectures:** [[SLEs/00 Progress]] (the algebra prerequisites for 2.1).

## Lecture notes
| # | Note | Lecture | Notes written | Practised with the tutor |
|---|---|---|---|---|
| 01 | [[01 Vectors]] | 1.1: vector operations, dot product | ✅ | ✅ 11/11: dot product computed by hand (component products, signs). Sign and zero rule landed via axis examples. 45° check completed — u=(1,0), v=(1,1) → cos θ = 1/√2 → 45°, derived from isosceles right triangle geometry. |
| 02 | [[02 Vectors and geometry]] | 1.2: arrows, length, angles, dot product meaning | ✅ | ✅ 11/11: sign ↔ angle (positive < 90°, zero = 90°, negative > 90°) solid. Length via Pythagoras and cos θ = (u·v)/(‖u‖‖v‖) complete. All slips re-tested unannounced. |
| 03 | [[03 Matrices]] | 1.3: matrix operations, matrix times vector | ✅ | 🟡 session 6 (08/11): $A\mathbf{x}$ by rows (dot products) and by columns ($4 c_1 + 2 c_2$), both gave $(10, 6, 2)$ in [[Worksheet matrix times vector]]. Slips: $2 \times 4$ read as 6 (fixed with $4 + 4$), and $(-1) \times 2$ got $-2$ correctly. 08/11: addition and scaling done in [[Worksheet matrix addition and scaling]] ($2A - B$ correct, all four entries). Shape rule: unsure until the diagram, then correct. Not yet: identity, transformations. |
| 04 | [[04 Systems of linear equations]] | 2.1: linear equations, three cases, back substitution, triangular form | ✅ | 🟡 session 1: elimination, three cases, parametrised sets, operations (slips on division and sign). session 2: triangular form, removing $x_1$ with the ratio multiplier (ratio missed 3 times). session 3: full $3\times3$ reduction solved, $(2,1,1)$ verified. Multipliers $\tfrac12$, $\tfrac32$, $-\tfrac53$ found with help (wrote $1/3$ once). Three cases: $0=1$ and $0=0$ right after a hint. Parametrised answer $(3-t, t)$ taught. Session 4: $x_1 - x_2 = 4$ parametrised answer $(4+t, t)$ correct first time. Unannounced ratio item: $\tfrac23$ chosen, correct $\tfrac32$; then $\tfrac12$ correct with target ÷ pivot. Session 4 also: the open $3\times3$ reduction finished ($x = (1.875, -0.25, 4)$, checked in the second equation), after step-by-step scaffolding on the elimination. Slips: the multiplier taken from the target coefficient, the pivot coefficient left out of the subtraction, and $-x_3 = -4$ read as $-3$. Session 6 (08/11, continued): the unannounced $3\times3$ finished in [[Worksheet 3x3 elimination]]. Built 3 × E3 and 2 × E1 alone, removed $x_1$, then $3\times$R3 − R2 removed $x_3$ with multiplier 3 found from $-1 \times 3 = -3$. Solved $x = (1, 2, -1)$ and checked all three equations ✅. Slips: multiplier sign first tried as $-3$ (fixed by checking $-1 \times -3 = 3$), and in the E2 check $6 - 2 + (-1)$ read as 5 (negative term treated as positive). Topic 2.1 complete. Records: [[04 Systems of linear equations]] |

| 05 | [[05 Gauss-Jordan elimination]] | 2.2: augmented matrices, echelon forms | ✅ | ❌ not started |
| 06 | [[06 Eigenvectors and eigenvalues]] | 2.3: definition, $(A - \lambda I)\mathbf{x} = \mathbf{0}$ | ✅ | ❌ not started |
| 07 | [[07 Matrix multiplication and inverses]] | 3.1: matrix product, transpose, inverse, $(A \mid I)$ | ✅ | ❌ not started |
| 08 | [[08 Eigendecomposition]] | 3.2: decomposing a vector, $A = PDP^{-1}$, spectral, powers, compression | ✅ | ❌ not started |
| 09 | [[09 Singular value decomposition]] | 3.3: singular vectors, Gram matrix, $A = U\Sigma V^T$, PCA | ✅ | ❌ not started |
| 10 | [[10 Week 3 teaching prep]] | plan for the week 3 session: probe, dependency graph, 22-step arc | ✅ prepared | ❌ not started |
| 11 | [[11 Logic]] | 4.1: propositions, $\wedge \vee \neg \to \oplus$, truth tables, the pancake system | ✅ | 🟡 28/10: implication rows and the rewrite landed; De Morgan flip still not retrieved unaided |
| 12 | [[12 Boolean algebra]] | 4.2: the laws, De Morgan, simplifying, systems, DNF | ✅ | 🟡 28/10: reached De Morgan by law; the fixed laws and DNF not taught yet |
| 13 | [[13 Logic teaching prep]] | plan for the topic 4 session: prerequisites, dependency graph, 12-question probe, 27-step arc | ✅ prepared | 🟡 28/10: steps 1–5, 9 and 19 used; the rest queued |
| 14 | [[14 Number representation]] | 5: index and review limits for all three parts | ✅ | ❌ not started |
| 15 | [[15 Binary numbers and arithmetic]] | 5.1: place value, width, conversion, carry and borrow | ✅ | ❌ not started |
| 16 | [[16 Signed integers and binary fractions]] | 5.2: ones' and two's complement, overflow, binary fractions | ✅ | ❌ not started |
| 17 | [[17 Floating-point numbers and rounding]] | 5.3: floating-point layout, special values, rounding error | ✅ | ❌ not started |
| 18 | [[18 Number representation teaching prep]] | plan for the lecture 5 session: diagnostic and six lessons | ✅ prepared | ❌ not started |
| 19 | [[19 Statistics and types of data]] | Stats 1.1 (week 6): what statistics is, observations and variables, levels of measurement | ✅ | ❌ not started |
| 20 | [[20 Describing data visually]] | Stats 1.2: stem-and-leaf, histograms, Sturges, shape, scatter plots, deceptive graphs | ✅ | ❌ not started |
| 21 | [[21 Numerical summaries]] | Stats 1.3: mean/median/mode, variance, standard deviation, quartiles, fences, correlation, skewness | ✅ | ❌ not started |
| 22 | [[22 Statistics teaching prep]] | plan for the week 6 session: probe, eight lessons, car-data capstone | ✅ prepared | ❌ not started |
| 23 | [[23 Probability basics]] | Stats 2.1: random experiments, sample spaces, events, empirical/classical/subjective, law of large numbers | ✅ | ❌ not started |
| 24 | [[24 Rules of probability]] | Stats 2.2: complement, addition laws, conditional probability, multiplication laws, odds, independence, redundancy | ✅ | ❌ not started |
| 25 | [[25 Contingency tables and tree diagrams]] | Stats 2.3: marginal, joint and conditional from a table, relative frequencies, tree diagrams | ✅ | ❌ not started |
| 26 | [[26 Bayes theorem and counting]] | Stats 2.4: Bayes' theorem, prior and posterior, base rates, counting rule, factorials, permutations, combinations | ✅ | ❌ not started |
| 27 | [[27 Probability teaching prep]] | plan for the probability session: probe, ten lessons, fraud-detector capstone; worksheets [[Worksheet probability rules]], [[Worksheet MBA contingency table]], [[Worksheet Bayes pregnancy test]], [[Worksheet counting]] | ✅ prepared | ❌ not started |
| 28 | [[28 Discrete distributions]] | Stats 3.1: random variables, discrete distributions, expected value and variance, uniform, Bernoulli, binomial, at most / at least | ✅ | ❌ not started |
| 29 | [[29 Continuous distributions]] | Stats 3.2: density curves, continuous uniform, normal distribution, z-scores and the z table, inverse normal | ✅ | ❌ not started |
| 30 | [[30 Sampling and estimation]] | Stats 3.3: sampling, estimators, bias, efficiency, consistency, standard error, central limit theorem | ✅ | ❌ not started |
| 31 | [[31 Hypothesis testing concepts]] | Stats 4.1: null and alternative, Type I/II errors, alpha, beta, power, tails, critical value | ✅ | ❌ not started |
| 32 | [[32 Hypothesis test worked example]] | Stats 4.2: z-test for a mean (known sigma), right- and two-tailed, p-value, confidence interval | ✅ | ❌ not started |
| 33 | [[33 Correlation test and simple regression]] | Stats 4.3: t-test for correlation, regression line, least squares, residuals, R-squared | ✅ | ❌ not started |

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

- **[[19 Statistics and types of data]]:** the book-weighing example's numbers are garbled in the audio ("two grams"); I reconstructed 300 g and 600 g, which fit "half the weight" and "now weighs 400". Absolute zero is spoken as "-20 and 73 degrees", i.e. −273.15 °C. Education as an ordinal variable is my classification, not the lecturer's.
- **[[20 Describing data visually]]:** the lecturer's spoken cumulative running total is garbled; the note uses the slide's 2, 26, 37, 41, 42, 44. The 44 P/E values, the six-bin table and the Sturges table were read from slides 3-26, 3-38 and 3-35. "Position of each bin" for the frequency polygon is read as the bin midpoint (not stated).
- **[[21 Numerical summaries]]:** slide 4-94 prints 88.0% for Chebyshev $k = 3$ (exact 88.9%); the growth-rate slide ends "= 0.92" (it is 0.0925, i.e. 9.2%); the "5% trim mean" uses `TRIMMEAN(Data,0.10)` (10% in total). The quartiles 107 and 126 come from including the median in each half (excluding it gives $Q_1 = 106.5$). The standard deviation, CV, skewness and kurtosis of the car data are my calculations; the lecture shows only the formulas.
- **Week 6 slides:** the PDF slides are not in the project; the notes read the key slides from video frames.
- **Stats 2.1–2.4 (probability, downloaded 19/11):** slides 4–63 read from video frames; every number in notes 23–26 is from a slide and checked in Python. Slips found: slide 12 prints $2118/100000 = 0.2118$ (it is 0.02118); the audio says $0.28 + 0.12 = .48$ (slide: .40); slide 37 prints $0.03^3 = .00027$ (it is .000027, as slide 38 says); the audio says "two letters and three four digits" for the SKU (slide: four digits); and at 00:19:18 of 2.4 the audio says you *multiply* by $r!$ for combinations (it's divide, as the slide and his own example show). The 2.3 audio garbles almost every number in the MBA and fund tables, so those come from slides 39–46.

## Weak spots so far (from the SLEs sessions)
- Writing answers with labels: "x = 7, y = 3".
- Chaining the 6 substitution steps without help.

## Weak spots to watch in topic 4
- **A false premise makes an implication true.** Not practised yet; practice 5, 9 and 12 of [[11 Logic]] test exactly this.
- **De Morgan without flipping the operator.** The single most likely error in [[12 Boolean algebra]].
- **Filling an implication column by hand.** Use the lecturer's rule: mark every row where the left side is false as 1, then check only the rest.
- **Reading $\vee$ as exclusive.** Same confusion as `and`/`or` in Python, which is already logged in [[Principles of Programming/00 Progress]].
- **Keeping the $\lnot$ on the left of an implication.** 29/11, practice paper Q4: wrote $a \vee \lnot d$ for $a \rightarrow \lnot d$ (needs $\lnot a \vee \lnot d$). Then marked $a \rightarrow \lnot d$ true at $a=1$, $\lnot d=0$. Fixed by the lecture rule (false only when the left side is 1 and the right side is 0); see [[Worksheet practice paper - logic]].
- **Fill the variable columns by the rule, not by a guessed pattern.** 29/11, Q4 truth table: wrote 0,0,1,1 for $d$ (the pattern for $c$), and once wrote $b = 0$ for rows 5 to 8 (it changes every four rows). Both fixed by counting the block length per column (4.1, 00:23:03–00:23:09).

### From the live session on 28/10
- **De Morgan's operator flip does not come unprompted.** Four misses, every one of them negating both sides and keeping the operator; correct only when the stem forced the row procedure. Understanding closed, retrieval open. The learner has said they won't draw truth tables during practice, so the drill has to run on sentences alone: *neither/nor* $\to \wedge$, *not both* $\to \vee$.
- **"If $A$ then $B$" was being read as "$A$ and $B$"** ("if the file exists it can be deleted" $\to E \wedge D$). A structural miss, repaired in-session with the vase-cost argument — the conjunction would demand you break the vase — and verified once on the alarm case. Re-test it unannounced; one clean answer is not settled.
- **The instrument that worked: the count signature.** 3 true rows ↔ OR of negations, 1 true row ↔ AND of negations. It produced the right answer whenever the stem asked for a row count, so the drill is to make it the first move rather than the fallback.
- **What landed:** the single false row of an implication with its reason attached, the rewrite $A \to B \equiv \neg A \vee B$ (file, alarm and vase cases), a formula read as a whole column rather than one value, and "every row where the premise fails reads 1".

## Next session
- **EXAM 3 Jan (26/12 plan):** the past papers settle the template; see [[39 Past papers analysis]] (Jan 2026 and Apr 2026 are near twins). Bring the printed formula sheet + the PDF of [[42 Exam sheet (bring this)]] (19 pages, exported with Better Export PDF: Default margins, footer only, 85%; snippet `config/obsidian-snippets/afods-print.css`). 40 and 41 are superseded. **Next:** sit [[Worksheet past paper Jan 2026]] with only those two, mark it, fix the page, then Apr 2026, then 2025. IEEE bias is 127 (2026 papers print the hint). Sample-size question: the recordings have no method; using the sheet's $z_{calc}$ rearranged, labelled not from the lecture. Revision notes (not to bring): [[34 Exam crib sheet]], cards 35-38.
- **Practice paper, question 4 (logic), done 29/11:** [[Worksheet practice paper - logic]]. (a) full truth table, rows 1 to 16, checked. (b) DNF read off the truth table: 11 clauses, one per row where $\delta = 1$, checked against $\delta$ on all 16 rows. Not simplified (the lecture's DNF rules don't need it; 4.2, 00:32:12).
0. **Practice paper (Task 2 done 26/11):** Task 1 complete — [[Worksheet practice paper - vectors]]. **Task 2 complete** — [[Worksheet practice paper - eigenvectors]]: (a) sets and one concrete eigenvector per eigenvalue for 2, 4, −4, each checked with the lecture's columns method; (b) $P$, $D$ and $P^{-1}$ (inverse via annotated $R$-operations on $(P\mid I)$, then $PP^{-1}=I$), giving $A=PDP^{-1}$; (c) $A^5+3A^3=P(D^5+3D^3)P^{-1}=\begin{pmatrix}-1104&-2768&-2544\\-1160&-168&-1272\\2320&-2096&1328\end{pmatrix}$, verified in Python against a direct power. **Remaining: Task 3 (SVD), Task 4 (Boolean logic).** Standings instruction from 26/11: for Tasks 3 and 4, skip the difficult parts and do only the straightforward ones. Also still owed: the learner's own written explanations for (a) and (c). Slips to re-test unannounced: arithmetic on the right-hand side of $(P\mid I)$ after a row operation, signs when subtracting a negative ($0-(-4)$), and the sign of odd powers of a negative diagonal entry ($(-4)^5$, $(-4)^3$). Pace note: asked to go faster and to use whole-row operations instead of one entry at a time; had to be reminded to follow lecture methods only. Re-test multiplying the two lengths before dividing in $\cos\theta$, and $(-9)^2=81$ later.
1. **Matrices (1.3), session 2 (08/11):** [[Worksheet matrix addition and scaling]] done: $2A - B = \begin{pmatrix} 5 & -6 \\ 2 & -1 \end{pmatrix}$, and the shape rule (same rows and same columns). Next: the identity matrix and transformations in [[03 Matrices]] (Parts 6–7), then the shape rule for products (3×2 times 2-vector gives 3 entries). Re-test unannounced: the shape rule and subtracting a negative entry. Re-test the sign of negative products unannounced.
**Topic 4 (Logic) session 1 ran on 28/10.** The probe was cut short because the first three questions were enough to place the edge; Session A steps 1–5 and the De Morgan step were taught. One capability is still open — the flip, taught but not retrievable.
1. **Open with the flip drill:** six or so sentences, no truth tables, interleaved with implication rewrites so the target is never the active one. Stop when it comes unprompted twice in a row.
2. **Then the fixed laws** (annulment, identity, idempotent, complement, absorption) — untouched so far.
3. **Then DNF** (steps 23–27 of [[13 Logic teaching prep]]) — untouched.
4. **Re-test unannounced:** "if $A$ then $B$" read as a conjunction. One correct answer last session is not enough.
5. The Python tie-in still stands: `not (a and b)` is `not a or not b`, and brackets after `not`.

**Statistics 2, probability (new, 19/11):** run [[27 Probability teaching prep]] after week 6. Start with its probe (percent → decimal, dividing decimals, "of those"). Notes 23–26 and four worksheets are written; nothing has been taught yet.

**Week 6 Statistics (new):** run [[22 Statistics teaching prep]]. Start with its probe (the summation sign, squaring negatives, sorting). Notes [[19 Statistics and types of data]], [[20 Describing data visually]] and [[21 Numerical summaries]] are written; nothing has been taught or practised yet.

**Lecture 5 (new):** run [[18 Number representation teaching prep]]. Start with its diagnostic; the lessons run from binary place value up to explaining floating-point rounding error.

**Week 3 (new):** run [[10 Week 3 teaching prep]]. Start with the probe. The dot product, matrix-times-vector, Gauss-Jordan and eigenvectors are all still ❌ in practice, and week 3 builds on them.

**Week 1–2 catch-up (from before):**
1. Warm-up from [[SLEs/00 Progress]]: one try-pairs table, answer with labels.
2. ✅ Dot product complete (45° check done, all slips re-tested unannounced).
3. ✅ Three cases and $3\times3$ elimination taught (session 3). Slips to re-test: multiplier as ratio ($1/3$ vs $3/2$), sign when subtracting a negative, division in $-5x_2 = 4$.
4. ✅ Parametrised answer for $x_1 - x_2 = 4$ done (session 4). ✅ Open $3\times3$ reduction finished with scaffolding (session 4). Next: resume the unannounced $3\times3$ (session 5, paused) in [[Worksheet 3x3 elimination]]. ✅ Session 6 (08/11): the worksheet is finished, $x = (1, 2, -1)$, all three equations checked. Re-test unannounced next time: the sign of a multiplier (target ÷ pivot with a negative pivot) and a negative term in a substitution check.
5. Then [[05 Gauss-Jordan elimination]] (the same algorithm, shorter notation).

## Session ratings
| Date | Built | Independent | Hints / scaffolding | Slips | Evidence |
|---|---|---|---|---|---|
| 26/11 | Practice paper Task 2(a)–(c): eigenvector sets and one vector per eigenvalue for 2, 4, −4; $P$, $D$, $P^{-1}$ via $(P\mid I)$; $A^5+3A^3$ by the power shortcut | Pivot choice and row-multipliers (all "divide row 1 by −2 / −16 / −12" style answers on first ask); reading reduced rows back into equations and substituting $x_3=t$ after the first instance; the diagonal entries of $D$; two of the three $D^5+3D^3$ values | Entry-by-entry prompts for every row operation (a hint each, no blocks written); the first columns-method check was demonstrated step by step; the pen-and-paper multiplication layout had to be pointed out after the learner asked for it | $0-(-4)$ as $-4$; $-16\div(-16)$ as $0$; $-12\div(-12)$ as $0$; $-20\div(-2)$ as $-10$; $(-2)\times(-2)$ as $-4$; right-hand-side signs after $R_1-R_3$ ($1-(-2)$ as $-1$); $(-4)^5+3(-4)^3$ sign; two third-entry signs in the second product | All three eigenvector checks pass by hand; $PP^{-1}=I$ by hand; $A^5+3A^3$ equals a direct Python computation; $PDP^{-1}=A$ verified in Python. Not observed: whether the same steps run unaided, and the learner's written explanations for (a) and (c) are not written yet |
