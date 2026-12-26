---
topic: The one double-sided page to bring (with the printed formula sheet)
lecture: "built from the 2024-2026 past papers, the lectures and the Revision Session; see 39 Past papers analysis"
---

> [!warning] Superseded by [[42 Exam sheet (bring this)]]. Don't print this one.
# SIDE 1 — Q1 Logic & binary · Q2 Matrices

> [!abstract] Q1 · Truth table (4.1, 00:21:39)
> **Rows:** the rightmost variable goes 0,1,0,1; the next 0,0,1,1; the next 0000,1111. That's $2^n$ rows.
> **Columns:** one per variable, one per $\neg X$, **one per sub-formula** ($\varphi_1,\varphi_2,\dots$), then the whole formula.
>
> | X | Y | ∧ | ∨ | ⊕ (differ) | X→Y (0 only for 1→0) | X↔Y (same)* |
> |---|---|---|---|---|---|---|
> | 0 | 0 | 0 | 0 | 0 | 1 | 1 |
> | 0 | 1 | 0 | 1 | 1 | 1 | 0 |
> | 1 | 0 | 0 | 1 | 1 | **0** | 0 |
> | 1 | 1 | 1 | 1 | 0 | 1 | 1 |
>
> - **Satisfying assignments:** the rows where the final column is 1. Write "$A=1, B=0, C=1$; …".
> - **Equivalent?** Two formulas are equivalent iff their final columns are identical **in every row**. "If P then Q" = $P\to Q$; "either not P or Q" = $\neg P\vee Q$.
> - Fill ∧ by finding its 1s and → by finding its 0s. Re-check what you copied from the paper.
>
> *↔ is not in the recordings I have. It is 1 when both sides are equal.

> [!abstract] Q1 · DNF (4.2, 00:29:55)
> **DNF = an OR of clauses, each clause an AND of literals; ¬ only on single letters; no nesting.**
> - Not DNF: it contains ⊕, → or ↔; there is a ¬( … ); or there is an ∨ inside a clause (that's CNF).
> - Still DNF: $U\wedge V\wedge W$ (one clause); $U\vee V\vee W$ (three one-letter clauses).
> - **Full DNF from the table** (00:31:08): one clause per row where the formula is 1. Write $X$ if it's 1 there and $\neg X$ if it's 0, then OR the clauses together. E.g. rows 101 and 110 give $(A\wedge\neg B\wedge C)\vee(A\wedge B\wedge\neg C)$.

> [!abstract] Q1 · Binary (Lecture 5 Parts 1–2)
> **Place values:** … 8 4 2 1 **.** ½ ¼ ⅛ 1/16. E.g. $1001.1001_2=8+1+\tfrac12+\tfrac1{16}=9.5625$.
> **Subtraction, column by column from the right** (Part 1, 00:20:49): $0-1$ → **borrow** from the left; the borrowed 1 is worth **2** here. Lecture example: `1000 − 0101 = 0011` (8 − 5 = 3). **Check in decimal**, and keep 4 bits.
> **Two's complement word:** leading 1 means negative. Flip all the bits, add 1, convert, then put a − in front.

> [!abstract] Q1 · IEEE 754 single: `s | eeeeeeee (8) | fffff… (23)`. Bias **127 = 01111111**
> 1. Sign: + → 0, − → 1.
> 2. Fraction → binary: **×2**, write down the whole part, keep only the fraction, and stop when it reaches 0 or repeats.
> 3. Normalise to $1.\text{xxx}\times2^{e}$ (move the point to just after the first 1).
> 4. $E=e+127$, as 8 bits. Take away 128, 64, 32, 16, 8, 4, 2, 1 in turn: 1 if it fits, 0 if not.
> 5. Fraction field = the bits **after** the leading 1, padded with 0s to 23. If the fraction repeats, round: next bit 1 → add 1.
> 6. Write `s | E | fraction` with the bars.
>
> Lecture example: $-0.75=-0.11_2=-1.1_2\times2^{-1}$, $E=126$, giving `1 | 01111110 | 1000…0`.
>
> | $2^{-1}$ | $2^{-2}$ | $2^{-3}$ | $2^{-4}$ | $2^{-5}$ |
> |---|---|---|---|---|
> | 0.5 | 0.25 | 0.125 | 0.0625 | 0.03125 |

> [!abstract] Q2 · Computations (3.1, 00:08:38; Rev 00:27:06)
> - Left matrix on the left, the next one **above-right**, the answer in the gap. For a chain, put the third above-right of the second.
> - Entry $(i,j)$ = row $i$ (left) · column $j$ (above). $(m\times n)(n\times p)\to m\times p$.
> - Scalar × matrix: every entry. Matrix + matrix: entry by entry, same size only.
> - Write each row × column out; **big minus signs**.

> [!abstract] Q2 · Eigenvalue from a **given** eigenvector (2.3, 00:04:25: $A\mathbf v=\lambda\mathbf v$)
> 1. Compute $A\mathbf v$.
> 2. Compare it with $\mathbf v$, entry by entry: $A\mathbf v=\lambda\mathbf v$. $\lambda$ = (entry of $A\mathbf v$) ÷ (matching **non-zero** entry of $\mathbf v$).
> 3. Check that the same $\lambda$ works for **every** entry.
>
> Write: "By definition $A\mathbf v=\lambda\mathbf v$. $A\mathbf v_1=(\dots)=\lambda(\dots)$, so $\lambda_1=\dots$"

> [!abstract] Q2 · $P$, $D$, $P^{-1}$ (3.2, 00:08:31; 3.1, 00:25:45)
> - **P:** "the eigenvectors $\mathbf v_1,\mathbf v_2,\mathbf v_3$ as columns, in that order."
> - **D:** "a diagonal matrix the same size as $A$, with the eigenvalues on the diagonal **in the same order** as the columns of $P$, and 0 elsewhere."
> - **$P^{-1}$, explained:** "Write the augmented matrix $(P\mid I)$. Apply Gauss–Jordan row operations (swap rows, multiply a row by a non-zero number, add a multiple of one row to another) until the left side is $I$. The right side is then $P^{-1}$. If the left side cannot become $I$, $P$ has no inverse."
> - **Eigenvector for a given λ:** $(A-\lambda I)\mathbf x=\mathbf 0$ (subtract λ from the diagonal only), Gauss–Jordan, then call the free variable $t$ and take $t=1$.
> - **Spectral decomposition** (3.2, 00:09:36): for a **symmetric** $A$, $P$ can be **orthogonal** ($P^{-1}=P^T$), so $A=PDP^T$.
> - **SVD** (less likely; absent in 2026): see card 36.

---

# SIDE 2 — Q3 Data & probability · Q4 Tests & lines

> [!abstract] Q3 · Data type + level (Stats 1.1, 00:07:39–00:19:30). Give **both**, each with a reason
> **Type:** **categorical** (labels, no arithmetic) / **discrete numerical** (counts: 0, 1, 2…) / **continuous numerical** (measured, any value in a range).
> **Level:** natural order? no → **nominal**. Equal, meaningful gaps? no → **ordinal**. True zero (0 means none)? no → **interval**, yes → **ratio**.
> - °C and °F → interval: 0 is not "none". Calendar dates → interval as well (not from the lecture).
> - Durations, speeds, counts, weights → ratio.
> - The lecture's own table lists age in whole years as "numeric, discrete".
>
> Write: "Continuous numerical, ratio: measured on a scale, and 0 km/h means no speed."

> [!abstract] Q3 · Which average is allowed (Stats 1.1 levels; 1.3)
> | Level | Mode | Median | Mean |
> |---|---|---|---|
> | nominal | ✓ | ✗ (no order) | ✗ |
> | ordinal (e.g. price bands) | ✓ | ✓ | ✗ (gaps unequal) |
> | interval / ratio | ✓ | ✓ | ✓ |
>
> - **Frequency table:** mean $=\sum f x\div\sum f$. **Median:** sort, position $(n+1)/2$, found with running counts. **Mode:** the most frequent value.
> - **"Is it sensible?"** With skew or outliers, the median beats the mean.

> [!abstract] Q3 · Contingency table with missing entries (Sec 2.3)
> 1. Redraw the **whole** table, totals included.
> 2. Every row adds to its row total, every column to its column total, and everything to the grand total.
> 3. **Turn each "given" into a count:** $P(\text{Youth}\mid\text{Hardback})=\tfrac12$ means Youth∩Hardback $=\tfrac12\times$(Hardback total). The condition (after the bar) is the **total you divide by**.
> 4. Fill in whatever one more step makes possible, and repeat.
> 5. Check all the sums.
>
> **Conditional from the table:** $P(A\mid B)$ = cell ÷ **total of B's row or column**.
>
> Show each line: "Hardback total $=50-24=26$, so Youth∩Hardback $=\tfrac12(26)=13$."

> [!abstract] Q4 · Sort scatterplots by $r$ (Stats 1.3, 00:32:00)
> $r$ runs from −1 to +1. Tight falling line ≈ −1; loose fall: negative, nearer 0; no pattern ≈ 0; loose rise: positive; tight rising line ≈ +1. Give one reason per plot: **direction** and **how tight**.

> [!abstract] Q4 · Hypotheses (Sec 4.1, 00:15:21). **$H_0$ always holds the "=" part**
> | Worry | $H_0$ | $H_1$ | Test |
> |---|---|---|---|
> | too **low** ("underfilling", "not less than 500") | $\mu\ge500$ | $\mu<500$ | left-tailed |
> | too **high** ("at most 1 minute", "1 min or less") | $\mu\le1$ | $\mu>1$ | right-tailed |
> | **either way** ("exactly 500 on average") | $\mu=500$ | $\mu\neq500$ | two-tailed |
>
> Type I = reject $H_0$ when it is true; Type II = fail to reject when it is false. Compare the **costs** in the story's own words.

> [!abstract] Q4 · Sample size needed to reject (not from the lecture: the sheet's $z_{calc}$ rearranged)
> 1. Hypotheses and tails as above, then the critical $z$ from the sheet: left-tailed α = .05 → **−1.645**; two-tailed .05 → **±1.96**.
> 2. If **variance** is given, $\sigma=\sqrt{\text{variance}}$ (variance 25 → σ = 5).
> 3. Put the "true" mean in as $\bar x$: reject when $\dfrac{\bar x-\mu_0}{\sigma/\sqrt n}\le-1.645$.
> 4. Solve: $\sqrt n\ge\dfrac{1.645\,\sigma}{|\bar x-\mu_0|}$, so $n\ge(\dots)^2$. **Round up** to a whole number.
>
> E.g. $\mu_0=500$, true 495, σ = 5: $\sqrt n\ge1.645$, $n\ge2.71$, **n = 3**.

> [!abstract] Q4 · Lines: $y=b_0+b_1x$ (Sec 4.3, 00:10:26–00:16:15)
> - **Slope** = the change in $y$ per **1** unit of $x$ (e.g. £ per mile). "Charges more per mile" = the bigger slope.
> - **Intercept** = $y$ at $x=0$ (a fixed charge). Meaningful only if $x=0$ is realistic and inside the data.
> - **Choose for a given x:** substitute into **both** lines and compare, with units.
> - **Extrapolation** (far outside the data, or solving backwards for an unrealistic $x$): not sensible. Say why.
> - Correlation is not cause.
> - Estimate from a plot: $b_1$ = rise ÷ run; $b_0$ = where the line crosses $x=0$. $R^2$ is near 1 if the points hug the line and near 0 if scattered.

> [!abstract] Other past-paper items (2024–2025)
> - **Is it a CDF?** (Sec 3.1, 00:06:49) It must never decrease, stay between 0 and 1, and end at 1.
> - **Normal with mean 0:** it is symmetric, so $P(x>a)=P(x<-a)$ and $P(-a<x<a)=1-2P(x>a)$.
> - **Formula sheet p. 2:** z tables (middle area .90 → 1.645, .95 → 1.96).
