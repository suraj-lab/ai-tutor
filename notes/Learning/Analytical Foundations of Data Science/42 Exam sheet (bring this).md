---
topic: Exam sheet, 2 sides, to bring with the printed formula sheet (replaces 40 and 41)
lecture: "all BUCI091H7 lectures + Revision Session; layout from the note-methods research: comparison tables, a decision tree, one worked example per method, a mistakes list"
---
# SIDE A — What is the question asking? → method → trap

**Use it like this:** read the question, find its row, and **decide the method before you look at anything else**. Then use the formula sheet or side B. Check the trap column at the end.

**Formula sheet:** p.1 has descriptive stats (mean … CV, MAD, z, IQR, covariance, r), odds, the addition, conditional and multiplication laws, Bayes, $_nP_r$, $_nC_r$, and the discrete E(X), Var and uniform. p.2 has the binomial, continuous uniform, normal, standard error, Type I/II and power, $z_{calc}$, regression, $t$ for $r$, $b_1$, $b_0$, $R^2$, the **z table (middle area)** and the **critical values**.

### 1 · Logic and binary (Q1)

| The question asks… | Method (when it applies) | Trap / check |
|---|---|---|
| all satisfying assignments | truth table: a column per variable, per $\neg$variable, per sub-formula, then the whole formula (4.1, 00:21:39). Answer = the rows where it's 1 | variable columns by block: rightmost 0,1 · next 00,11 · next 0000,1111 |
| are two sentences or formulas equivalent? | translate: "if P then Q" = $P\to Q$; "either not P or Q" = $\neg P\vee Q$. One table, compare the final columns | equivalent only if they match in **every** row |
| is it in DNF? | an OR of AND-clauses, with $\neg$ only on letters (4.2, 00:29:55) | ⊕, →, ↔, ¬( ) or ∨ inside a clause → not DNF. One clause, or only single letters → still DNF |
| write it in (full) DNF | one clause per true row: $x$ if 1, $\neg x$ if 0, then OR them (4.2, 00:31:08) | every clause names **every** variable |
| simplify, or prove a law | double negation, De Morgan (inwards), distribute, absorption $A\vee(A\wedge B)=A$ (4.2) | De Morgan **flips** ∧↔∨ |
| value of $X\to Y$ | false **only** for 1→0; $X\to Y\equiv\neg X\vee Y$ (4.1, 00:20:48) | the ¬ goes on the **left**: $a\to\neg d\equiv\neg a\vee\neg d$ |
| is a system consistent? | AND the formulas together; one satisfying row = consistent (4.2, 00:19:34) | |
| binary ↔ decimal | place values …8 4 2 1 . ½ ¼ ⅛. Integer → binary: ÷2, remainders read **bottom-up** (L5 P1, 00:12:00) | fraction → binary: ×2, bits read **top-down** (L5 P2, 00:16:09) |
| 4-bit subtraction | column by column; a borrowed 1 is worth **2** (L5 P1, 00:20:49) | check in decimal; keep 4 bits |
| two's complement word | top bit 1 → negative: flip, +1, convert, put a − in front (L5 P2, 00:05:55) | 4 bits: −8 … +7 |
| did it overflow? | two positives → negative, or two negatives → non-negative (L5 P2, 00:10:54) | a carry out is **not** overflow |
| IEEE 754 single | sign → ×2 binary → $1.\text{x}\times2^e$ → $E=e+\mathbf{127}$ (8 bits) → 23 fraction bits after the 1 → round (L5 P3) | the leading 1 is not stored. E = 0: zero or subnormal; E = 255: ∞ or NaN |
| why rounding error? | finite bits; 1/3 and 0.1 repeat in binary; subtracting nearly equal numbers (cancellation) (L5 P3, 00:11:34, 00:14:06) | |

### 2 · Linear algebra (Q2)

| The question asks… | Method (when it applies) | Trap / check |
|---|---|---|
| length, distance, angle | $\lVert x\rVert=\sqrt{x\cdot x}$; distance $\lVert a-b\rVert$; $\cos\theta=\frac{x\cdot y}{\lVert x\rVert\lVert y\rVert}$ (1.2) | dot product sign: + means under 90°, 0 means 90°, − means over. Rank angles by cos: biggest cos = smallest angle |
| matrix/vector computations | the layout on side B; entry = row · column; $(m\times n)(n\times p)$ (3.1, 00:08:38) | $AB\ne BA$; the inner sizes must match |
| solve a system | Gauss–Jordan on $(A\mid b)$ (2.2) | zero row with non-zero right side → no solution; a free variable → $t$ |
| eigenvalue for a **given** $v$ | compute $Av$; $\lambda$ = ratio to $v$ (2.3, 00:04:25) | check **all** entries; $\mathbf 0$ is never an eigenvector |
| eigenvector for a given λ | $(A-\lambda I)x=0$, Gauss–Jordan, free variable $t$, take $t=1$ (2.3, 00:09:38) | subtract λ **from the diagonal only**; λ = −2 means **add** 2 |
| eigenvalues of a triangular or diagonal matrix | the diagonal entries (2.3, 00:18:06) | |
| build P, D | $P$ = the eigenvectors as columns; $D$ = the eigenvalues in the same order (3.2, 00:08:31) | "write down D" for 3 marks: don't compute P |
| $P^{-1}$ (compute or explain) | Gauss–Jordan on $(P\mid I)$ until the left is $I$ (3.1, 00:25:45). For 2×2: $\frac{1}{ad-bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$ | if the left can't become $I$ → no inverse |
| $A^k$, $A^5+3A^3$ | $PD^kP^{-1}$; $D^k$ = each diagonal entry to the power $k$ (3.2, 00:19:19) | |
| spectral decomposition? | **symmetric** $A$ ($a_{ij}=a_{ji}$) → $P$ orthogonal, $A=PDP^T$ (3.2, 00:11:46) | eigendecomposition: $P^{-1}$, any diagonalisable matrix |
| compute $A$ from $PDP^{-1}$ | take common scalars (e.g. ⅓) out of the outer matrices first | |
| describe the SVD | $U$: $m\times m$ orthogonal, columns = left singular vectors; $\Sigma$: $m\times n$ rectangular diagonal, holding the σ's in order; $V$: $n\times n$ orthogonal, columns = right singular vectors (3.3, 00:09:01) | describe the **general** $m\times n$ case. The columns of $V$ = the rows of $V^T$. Add the picture |
| σ, or a missing singular vector | $Av=\sigma u$ and $A^Tu=\sigma v$ (3.3, 00:02:00); or $\sigma=\sqrt{\text{eigenvalue of }A^TA}$ | $u$ has $m$ entries, $v$ has $n$ |
| compute $M$ from its SVD | $\sum\sigma_iu_iv_i^T$; take the roots out first (Rev 00:45:00) | unpaired columns of $U$ drop out; keep it exact |
| zero a σ; why it matters | drop that term; $M-M_1=\sigma_ku_kv_k^T$. Its largest absolute entry = the approximation error (3.3, 00:21:42; Rev 01:06:26) | small σ ≈ noise; this is compression |

### 3 · Data and probability (Q3)

| The question asks… | Method (when it applies) | Trap / check |
|---|---|---|
| data type + level | categorical / discrete / continuous. Order? Equal gaps? True zero? → N/O/I/R (Stats 1.1) | °C → interval; durations and counts → ratio; age in whole years → discrete (lecture's table). Give a reason **each** |
| time series or cross-sectional | one thing at regular times / many things at one time (1.1, 00:09:00) | a bare answer = a guess, 0 marks |
| which average fits | nominal → mode; ordinal → + median; interval/ratio → + mean (1.1) | with skew or outliers, the median is better |
| mean, median, mode | list: sort first. Frequency table: $\sum fx/\sum f$; median at position $(n+1)/2$ via running counts | bands (ordinal) → no mean |
| spread, quartiles, outliers | $Q_1$, $Q_3$ = medians of the halves; IQR; fences at $1.5$ and $3\,$IQR. Beyond 2 SD = unusual, beyond 3 = outlier (1.3) | flag outliers for checking, don't delete them |
| shape, skew | named by the **tail**; right skew: mode < median < mean; box plot: median right of centre → skewed **left** (1.2, 1.3) | label the axis |
| share within $k$ SDs | Chebyshev: at least $1-1/k^2$; normal: 68 / 95 / 99.7% (1.3, 00:18:30) | |
| correlation from plots | judge direction + how tight; $r$ from −1 to +1 (1.3, 00:32:00) | linear only; not cause |
| contingency table with gaps | totals first; turn each "given" into a count; condition = the total you divide by (Sec 2.3) | check every row and column sum |
| $P(A\mid B)$ from a table | cell ÷ **B's** row/column total (2.3, 00:05:58) | $P(A\mid B)\ne P(B\mid A)$ |
| or / and / not | addition law (minus the overlap); complement $1-P$; independent if $P(A\mid B)=P(A)$ (Sec 2.2) | add without the overlap only if mutually exclusive |
| "given" the reverse way | Bayes (sheet): name the events, list the givens, then substitute (Sec 2.4) | base rate: rare condition → many false positives |
| tree diagram | first branches marginal, then conditional; multiply along a path (2.3, 00:07:23) | |
| count the arrangements | boxes × choices; order matters → $P$, otherwise $C$ (2.4) | repeats allowed → plain counting rule |

### 4 · Distributions, tests, lines (Q4)

| The question asks… | Method (when it applies) | Trap / check |
|---|---|---|
| is this a valid distribution or CDF? | $P\ge0$, they sum to 1; a CDF never decreases and runs from 0 to 1 (Sec 3.1, 00:06:49) | |
| E(X), Var from a table | columns $x$, $P$, $xP$, $(x-\mu)^2P$ (3.1, 00:08:04) | check ΣP = 1 |
| binomial? | fixed $n$, 2 outcomes, the same π, independent (3.1, 00:26:20) → mean $n\pi$, SD $\sqrt{n\pi(1-\pi)}$ | at least $k$ = $1-P(\le k-1)$; give the SD as a decimal |
| uniform | discrete $\frac{1}{b-a+1}$; continuous $\frac{x-a}{b-a}$ (3.1, 3.2) | continuous has no "+1" |
| normal probability | standardise to $z$; symmetry: $P(-a<x<a)=1-2P(x>a)$ (3.2) | $P(X=c)=0$; sketch it and shade |
| score from a percentile | $x=\mu+z\sigma$ (3.2, 00:21:37) | |
| SE, range of sample means | $\sigma/\sqrt n$; $\mu\pm z\,\sigma/\sqrt n$, $z$ from the middle-area table (3.3) | variance → take the √ first |
| estimators, CLT | unbiased, efficient, consistent; $\bar x$ is nearly normal when $n\ge30$ (3.3) | a bigger $n$ does not fix bias |
| hypotheses, tails | the **tree below** (4.1, 00:15:21) | $H_0$ holds the "=" |
| Type I / II, α, β, power | sheet definitions, **in the story's words**; smaller α → bigger β (4.1) | compare the costs |
| test a mean (σ known) | 5 steps; $z_{calc}$ against the critical value; or p < α; or CI misses $\mu_0$ (4.2) | "fail to reject" ≠ "prove" |
| sample size to reject | the tree below (**not from the lecture**) | round **up** |
| is the correlation real? | $t=r\sqrt{\frac{n-2}{1-r^2}}$, d.f. $n-2$ (4.3, 00:04:08) | |
| read or compare lines | slope = change per 1 unit; intercept = value at $x=0$ (meaningful?); substitute for a given $x$ (4.3, 00:11:29) | units; don't extrapolate outside the data |
| line or $R^2$ from a plot | $b_1$ = rise/run; $b_0$ = where it crosses at $x=0$; $R^2$ near 1 = tight (4.3) | SST = SSR + SSE |

```text
HYPOTHESES → TEST → SAMPLE SIZE   (Sec 4.1 00:15:21; Sec 4.2; sample size not from the lecture)
What is the worry?
├─ too LOW  ("underfilling", "not less than μ0")  → H0: μ ≥ μ0   H1: μ < μ0   left tail   reject if z ≤ −1.645
├─ too HIGH ("at most", "or less", "no more")     → H0: μ ≤ μ0   H1: μ > μ0   right tail  reject if z ≥ +1.645
└─ EITHER   ("exactly", "on target")              → H0: μ = μ0   H1: μ ≠ μ0   two tails   reject if |z| ≥ 1.96
   (α = .05; other α: the sheet's critical-value table)
z_calc = (x̄ − μ0) / (σ/√n)   → past the critical value → reject H0 → say it in the story's words
How many samples? Put x̄ = the "true" mean, solve |x̄−μ0|/(σ/√n) ≥ z_crit → √n ≥ z_crit·σ/|x̄−μ0| → square → ROUND UP
```

---

# SIDE B — One worked example per method, in the lecture's layout

**Truth table** (4.1, 00:23:31): is $\neg X\vee Y$ the same as $X\to Y$?

| X | Y | ¬X | ¬X∨Y | X→Y |
|---|---|---|---|---|
| 0 | 0 | 1 | 1 | 1 |
| 0 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 | 0 |
| 1 | 1 | 0 | 1 | 1 |

The last two columns are identical, so the formulas are equivalent.

**Binary subtraction** (L5 P1, 00:20:49): `1000 − 0101 = 0011`, i.e. 8 − 5 = 3. The borrow travels left through the zeros; each borrowed 1 is worth 2.

**IEEE 754** (L5 P3, 00:07:17), encoding −0.75:

| Step | Working |
|---|---|
| sign | negative → 1 |
| ×2 table | 0.75 → 1.5 (**1**, keep 0.5) → 1.0 (**1**, keep 0): so $0.11_2$ |
| normalise | $1.1_2\times2^{-1}$ |
| exponent | $-1+127=126$ = 64+32+16+8+4+2 = `01111110` |
| fraction | the bits after the leading 1: `1`, padded to 23 |
| answer | `1 | 01111110 | 10000000000000000000000` |

**Matrix chain** (Felix, Rev 00:27:06): each answer goes under the matrix above it.
```
              [ 1 -2]   [-4  3]
              [-4 -1]   [-4  1]
   [-1  0]    [-1  2]   [ -4  -1]
   [-3 -3]    [ 9  9]   [-72  36]
```
For example, the entry $9$ is $(-3)(1)+(-3)(-4)=-3+12$.

**Eigenvalue from a given eigenvector** (definition 2.3, 00:04:25; numbers mine): $A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$, $v=(1,-1)$. Then $Av=(2-1,\ 1-2)=(1,-1)=1\cdot v$, so $\lambda=1$, and both entries agree.

**$(P\mid I)$** (3.1, 00:25:45; numbers mine):
```
[1  1 | 1 0]   R2−R1 →  [1  1 |  1  0]   R2÷(−2) → [1 1 |  1   0 ]   R1−R2 → [1 0 | ½  ½]
[1 −1 | 0 1]            [0 −2 | −1  1]             [0 1 |  ½  −½]            [0 1 | ½ −½]
```
So $P^{-1}=\begin{pmatrix}\tfrac12&\tfrac12\\\tfrac12&-\tfrac12\end{pmatrix}$. Check $PP^{-1}=I$.

**Contingency table** (Sec 2.3, 00:05:30): MBA programme × engagement, 360 students. Executive row: 6, 16, **15**, total **37**.
$P(\text{High}\mid\text{Exec})=15/37=0.405$: you divide by the **given's** total, not by 360.

**z-test** (Sec 4.2, 00:04:27): $\mu_0=216$, $\sigma=0.023$, $n=50$, $\bar x=216.007$.
$SE=0.023/\sqrt{50}=0.003253$, so $z=0.007/0.003253=2.152$.
Right-tailed: $2.152>1.645$ → reject. Two-tailed: $2.152>1.96$ → reject.

**Sample size** (rearranged, not from the lecture): $\mu_0=500$, true mean 495, σ = 5, left tail.
$\sqrt n\ge1.645\times5/5=1.645$, so $n\ge2.71$, so **n = 3**.

**Reading a line** (Sec 4.3, 00:11:29): Rent = 150 + 1.05 × SqFt.
Each extra sq ft adds **\$1.05** a month. \$150 at 0 sq ft is not meaningful: "you wouldn't be renting a room which has no space".

### Mistakes I make: error → the check that catches it

| Error (from my sessions) | Check |
|---|---|
| $0-(-4)$ written as $-4$ | minus a negative = **plus**: redo every "−(−)" |
| $-16\div(-16)$ written as 0; $(-2)(-2)$ as $-4$ | anything ÷ itself = **1**; negative × negative = **+** |
| $a\to\neg d$ rewritten as $a\vee\neg d$ | the ¬ goes on the **left** part: $\neg a\vee\neg d$ |
| De Morgan without flipping the operator | ¬(A∧B) → ¬A **∨** ¬B |
| truth-table variable columns guessed | block lengths 1, 2, 4 from the right; count them |
| "if A then B" read as A ∧ B | an implication is false only for 1 → 0 |
| answers without labels | write "$x_1=\dots$", "$\lambda_1=\dots$", "n = …" |
| *(add errors from the Jan 2026 attempt here)* | |
