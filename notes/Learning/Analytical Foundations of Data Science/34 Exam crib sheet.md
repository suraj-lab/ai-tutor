---
topic: Exam crib sheet (open book)
lecture: "all BUCI091H7 recordings; Revision Session EVENING (10/12, Felix Reidl and David Weston); sample paper AFoDSSampleExam.pdf; formula sheet 'Commonly Used Formulas.pdf'"
---
# Exam crib sheet — Analytical Foundations of Data Science

**The question:** what do I do, step by step, for each kind of question on the paper?
**The answer:** one section per question type, in paper order. Each gives the method from the lecture and from the revision session where the lecturers solved this exact paper, a lecture example with other numbers, what to write, and the traps. The sample paper's answers are in collapsed callouts, so try each question first.

> [!tip] The one idea
> The paper repeats a small set of question types. Statistics questions use only what is on the formula sheet. Logic, binary and matrices follow the sample paper. Find the type, follow its steps, and **write every step down**: "I don't aim to mark you down. I'm always trying to find things to mark you up with" (Rev 00:02:53).

**Timestamps:** "Rev" = the evening revision session (`Revision Session EVENING_default.txt`). Everything else is the topic lecture named in the heading.

## The paper and the rules on the day

| Q | Marks | Topics | Who marks it | Time (my suggestion: 1.2 min per mark) |
|---|---|---|---|---|
| 1 | 20 | (a)–(b) DNF, truth table; (c)–(d) two's complement, IEEE 754 | Felix (a, b), David (c, d) | 24 min |
| 2 | 30 | dot product, matrix products, eigendecomposition $D$, SVD | Felix | 36 min |
| 3 | 25 | first two stats lectures: data types, levels, box plot, Bayes, counting | David | 30 min |
| 4 | 25 | last two stats lectures: binomial, standard error, Type I error, regression | David | 30 min |

The real paper uses "exactly the same marking scheme" split: 20, 30, 25, 25 (Rev 00:03:48).

**What the lecturers said about the day:**

| Advice | Rev |
|---|---|
| Open book, but **don't bring too much**: the desks are small, and two hours is no time to study your notes. Write down what you need beforehand | 00:01:05–00:01:45 |
| **Print the formula sheet** and bring it. It also has the z tables for intervals and tests. You may add your own notes to it, e.g. number representation and linear algebra | 01:27:01–01:27:44 |
| Read the whole paper first, then **start where it's easiest** | 00:01:49–00:02:05 |
| Clear beats grammatical; spelling mistakes cost nothing | 00:02:05–00:02:19, 01:45:34 |
| Cross out with **one line**, so it can still be read and marked | 00:02:39–00:03:07 |
| Black pen. **No red or green** (marking colours), **no pencil**, no Tipp-Ex | 00:03:10–00:03:30 |
| **Non-programmable calculator.** No ruler needed: diagrams are sketches | 02:16:31–02:16:44 |
| Answering out of order is fine, but **label every part clearly** (e.g. "1(a)") and list the questions done on the booklet's front. Rough work goes at the back of the booklet | 02:15:38–02:16:31 |
| The paper is not released before the day | 00:03:38 |
| Marks: 70–80 is a first. Full marks is very rare, so don't be disappointed by 75 | 01:12:19–01:13:44 |

> [!note] Not from the lecture
> The time split is my suggestion: 120 min ÷ 100 marks = 1.2 min per mark. That leaves no spare time, so skip a stuck part and come back to it.

> [!warning] Conflicts and errors in the material
> 1. **The IEEE 754 exponent bias: 127 or 128?** The lecture says **127** three times: "what actually gets stored is the exponent plus 127" (Lecture 5 Part 3, 00:04:17), decode 129 − 127 = 2 (00:05:10), encode −1 + 127 = 126 (00:07:32). That is the real IEEE 754 single-precision bias. In the revision session, David said "add 128" (Rev 01:33:07, 01:41:13) and his model answer stores $128-3=125$ (on screen at Rev 01:39:20, and in `part-time worked examples.docx`). With 127, $1/7$ gives 124 = `01111100`. Python agrees: binary32 $1/7$ is `0x3E124925`. **My advice:** use 127 and write the reason in one line: "bias 127 for single precision (Lecture 5 Part 3)". The value, the lecture and the standard all agree on it. *(This is my judgement call: the recordings disagree with each other.)*
> 2. **Sample paper 2(b)** gives eigenvalues $-3, 3, 1$, but Python gets $-3, -1, 3$ for that matrix. Felix used the given values without checking (Rev 00:30:26), so do the same: don't recompute them.

---

# Question 1 — Logic and number representation

## 1(a) Is it in DNF? — 4.2 Boolean algebra (00:29:55–00:33:27); Rev 00:05:13–00:12:00

Plain words: DNF is an **OR of AND-groups**. Each group (a **clause**) is an AND of **literals**. A literal is a letter, or a letter with $\neg$ directly on it.

Felix's tip (Rev 00:07:26–00:07:58): **first write the DNF shape down in one line**, e.g. "$(\ldots\wedge\ldots)\vee(\ldots\wedge\ldots)$: ORs of clauses, only ANDs inside, $\neg$ only on variables, no nesting". It gives you a checklist for the rest of the question.

| Check | Fails if you see |
|---|---|
| Only $\vee$ between the clauses? | $\oplus$ or $\to$ anywhere |
| Only $\wedge$ inside a clause? | $\vee$ inside brackets |
| Is $\neg$ only on single letters? | $\neg(\dots)$, a negated clause |
| No nesting? | brackets inside brackets |

**The two trivial cases are both DNF** (Rev 00:09:01–00:10:26):
- $A \wedge C \wedge B$ is "a DNF formula with a single clause".
- $A \vee B \vee C$ is also DNF: "three clauses, but every clause contains only a single variable".

**Write:** "DNF" or "not DNF: [the one rule it breaks]", e.g. "not DNF: the formula uses the XOR connective" (Rev 00:08:28).

> [!success]- Sample paper 1(a) answer (Rev 00:06:48–00:11:54)
> 1 DNF. 2 not DNF: uses $\oplus$. 3 DNF: a single clause. 4 not DNF: a negated clause $\neg(A\wedge B)$. 5 DNF: the negations sit only on variables.

## 1(b) Satisfying assignments by truth table — 4.1 Logic (00:13:02–00:27:04); Rev 00:12:46–00:20:54

Plain words: a **satisfying assignment** is a row of 0s and 1s that makes the whole formula true.

1. Give the formula a name, e.g. $\psi$ (Rev 00:12:52).
2. **One column per variable** ("not negotiable"), **one column per clause**, then a last column for the whole formula (Rev 00:14:17–00:14:40).
3. Fill in the variables in the standard pattern. The **rightmost alternates 0, 1, 0, 1**, the next goes 0, 0, 1, 1, and so on, starting with 0 (Rev 00:15:23–00:15:35). 3 variables = 8 rows.
4. Fill each clause column by hunting for the **easy case**, not by working every row (Rev 00:19:07):
   - $X \wedge Y$: find where it is **true** (both 1), and write 0 in every other row.
   - $X \oplus Z$: true when the two **differ** (Rev 00:17:23).
   - $Z \to Y$: find where it is **false**, which is only $Z=1, Y=0$ ("one implies zero", Rev 00:18:19). Read the columns in the right order.
5. Last column: for an AND of clauses, look for rows with **all 1s**.
6. Answer in words: "The only satisfying assignment is $X=1, Y=1, Z=0$" (Rev 00:20:06).
7. **Check it again.** Copying the formula wrong is "exactly the mistake most likely to happen in an exam" (Rev 00:16:04, 00:20:38).

| $X$ | $Y$ | $X\wedge Y$ | $X\oplus Y$ | $X \to Y$ |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 1 |
| 0 | 1 | 0 | 1 | 1 |
| 1 | 0 | 0 | 1 | **0** |
| 1 | 1 | 1 | 0 | 1 |

> [!success]- Sample paper 1(b) answer
> Only $X=1, Y=1, Z=0$.

## 1(c) Two's complement word → decimal — Lecture 5 Part 2 (00:05:55–00:10:22); Rev 01:28:06–01:31:52

1. Look at the **most significant bit** (the leftmost). 1 means negative (Rev 01:28:38).
2. Negative: **flip the bits and add one**.
3. Convert to decimal, and put the minus sign in front.

**Write** (David's wording): "The most significant bit is 1, therefore the number is negative. Flip the bits and add one: `00…0010` + 1 = `00…0011`. In decimal $2^1 + 2^0 = 3$. So the number is −3." The leading zeros can be left out (Rev 01:30:19).

**Lecture example (4 bits):** `1110` → flip `0001` → add one `0010` = 2, so `1110` = −2.

> [!success]- Sample paper 1(c) answer
> −3.

## 1(d) Decimal → IEEE 754 single precision — Lecture 5 Parts 2–3; Rev 01:31:57–01:41:50

Layout: **1 sign bit | 8 exponent bits | 23 fraction bits.** David's summary (Rev 01:33:01): "convert the number into binary, put it into scientific notation, get the exponent, add [the bias], convert that into binary, combine it all together".

| Step | What to do | Source |
|---|---|---|
| 1 | Sign: positive → 0 | Rev 01:32:33 |
| 2 | Fraction → binary: **multiply by 2**, write down the whole part (0 or 1), carry on with the fractional part only. Stop when a value repeats | Lecture 5 Part 2, 00:16:09; Rev 01:33:27–01:35:06 |
| 3 | Scientific notation: move the point to just after the first 1, $1.\dots\times2^{e}$. "Shift it by 8" means $2^{-3}$ | Rev 01:40:33–01:41:04 |
| 4 | Stored exponent $E = e + \text{bias}$. The lecture's bias is 127 (see the conflict box at the top) | Lecture 5 Part 3, 00:04:17 |
| 5 | $E$ in 8 bits: take away 128, 64, 32, 16, 8, 4, 2, 1 in turn, writing 1 when it fits and 0 when it doesn't | Rev 01:36:42–01:38:12 |
| 6 | Fraction field: the 23 bits **after** the leading 1. "We don't need to remember this one because it's always going to be one" | Rev 01:41:30 |
| 7 | Round: if the bit after the 23rd makes it round up, add 1 to the last bit. "This number here makes it round up a bit" | Rev 01:39:16 |
| 8 | Write `s | eeeeeeee | fff…` with separators | Rev 01:38:31 |

Step 5 with numbers, for $E = 124$: $124-64 = 60$, $60-32 = 28$, $28-16 = 12$, $12-8 = 4$, $4-4 = 0$. Writing a 1 for each power that fits gives `0 1 1 1 1 1 0 0`.

**Lecture example (−0.75, Lecture 5 Part 3, 00:07:17–00:07:41):** $0.75 = 0.11_2 = 1.1_2 \times 2^{-1}$. Sign 1. $E = -1 + 127 = 126 = 01111110$. Fraction `100…0`.

This part has more marks for its work than 1(c) "to stratify people" (Rev 01:39:30–01:40:06), so show every step.

> [!success]- Sample paper 1(d) answer
> $1/7$: $2/7 \to 0$, $4/7 \to 0$, $8/7 \to 1$ (keep $1/7$), repeats. So $0.001001001\dots_2 = 1.001001\dots_2 \times 2^{-3}$.
> $E = -3 + 127 = 124 =$ `01111100`. The fraction's 23 bits are `00100100100100100100100`, the next bits `1001…` round it up.
> **`0 | 01111100 | 00100100100100100100101`**. David's model answer has `01111101` (125) here, from his bias of 128.

---

# Question 2 — Matrices

## 2(a)i Scalar times a dot product — 1.1 Vectors (00:17:06–00:20:35); Rev 00:21:51–00:23:25

Multiply matching entries and **add**: the result is one number. The scalar can go first or last, since "it commutes and it is associative" with the dot product, and "you don't even have to justify that" (Rev 00:22:47–00:23:10).

**Write:** $-2\big(0\cdot(-1) + (-3)\cdot 3 + 1\cdot(-3)\big) = -2(-12) = 24$.

## 2(a)ii Matrix × vector, then add — 1.3 Matrices (00:12:18–00:18:51); Rev 00:23:52–00:26:41

1. **Write the matrix left and the vector above-right** (Rev 00:24:31). It shows the size of the answer: a $2\times3$ times a 3-vector gives 2 entries.
2. Each entry = **row · vector**. Write each one out as a side calculation, even with a calculator (Rev 00:25:10).
3. Add the other vector entry by entry.

Felix slipped on a sign live: $-2\cdot(-3)$ is $+6$ (Rev 00:26:04). "Big minus signs… that's the number one source of errors" (Rev 00:26:33).

## 2(a)iii–iv Product of three matrices — 3.1 Matrix multiplication (00:06:19–00:15:31); Rev 00:26:56–00:30:14

Layout (3.1, 00:08:38): first matrix on the left, second **above and to the right**, answer in the gap. For a chain, Felix puts the **third matrix above, to the right of the second**. The second answer then goes under it, and nothing is copied out twice (Rev 00:27:06–00:27:49):

```
               [  B  ] [  C  ]
     [  A  ]   [ AB  ] [ ABC ]
```

Entry (row $i$, column $j$) = row $i$ of the matrix on the **left** · column $j$ of the matrix **above**. "Write everything down… if we can trace the error, it helps us give you more points" (Rev 00:28:41–00:28:55).

**Lecture example (3.1, 00:12:12):** row 1 of $A = (-2, 0, 1, 0)$ · column 1 of $B = (1, 0, 4, 0)$ $= -2 + 0 + 4 + 0 = 2$.

> [!success]- Sample paper 2(a) answers
> i. 24. ii. $\begin{pmatrix}-20\\-5\end{pmatrix}$. iii. $AB = \begin{pmatrix}-1&2\\9&9\end{pmatrix}$, then $\begin{pmatrix}-4&-1\\-72&36\end{pmatrix}$. iv. $\begin{pmatrix}-6&-18\\2&1\end{pmatrix}$.

## 2(b) Write down $D$ — 3.2 Eigendecomposition (00:07:32–00:09:08); Rev 00:30:20–00:32:23

**Read what is asked.** "You might be tempted to compute this eigendecomposition… that's not what's asked." It is worth **3 marks**, which tells you how much work it needs. Don't compute $P$ or $P^{-1}$ (Rev 00:30:49–00:32:08).

$D$ is a **diagonal** matrix the **same size as $A$** ($3\times3$). The **given eigenvalues** go on its diagonal and every other entry is 0.

**Write:** $D$, plus: "$D$ is a diagonal $3\times3$ matrix with the three eigenvalues of $A$ on its diagonal. Their order matches the eigenvectors in the columns of $P$."

> [!success]- Sample paper 2(b) answer
> $D = \begin{pmatrix}-3&0&0\\0&3&0\\0&0&1\end{pmatrix}$.

## 2(c)i Properties of $U$, $\Sigma$, $V^T$ — 3.3 SVD (00:08:47–00:14:12); Rev 00:34:10–00:44:19

**Describe the general $m\times n$ case**, not just the matrices on the page. Students who described only the given matrices got some marks, "but not often" (Rev 00:34:44–00:35:26).

**Remembering the sizes (Rev 00:36:26–00:38:20):** $\Sigma$ has the **same size as $M$** ($m\times n$). $U$ and $V$ are **square**. Then the multiplication rule fixes them: $U$ is $m\times m$ and $V$ is $n\times n$.

| Matrix | Size | Property | Contains |
|---|---|---|---|
| $U$ | $m\times m$ | **orthogonal**: $U^TU = UU^T = I$ (even orthonormal: columns of length 1) | its **columns** are the **left** singular vectors |
| $\Sigma$ | $m\times n$ | **rectangular diagonal**: zeros except the diagonal, which stops at the edge | the **singular values**, in order matching the left and right singular vectors in $U$ and $V$ |
| $V$ | $n\times n$ | **orthogonal** (orthonormal) | the **columns of $V$**, not of $V^T$, are the **right** singular vectors. So the rows of $V^T$ are |

"Orthogonal is the thing that I would be looking for" (Rev 00:39:18). Orthonormal is a bonus.

**The triples** (Rev 00:42:39–00:43:41): $(\mathbf u_1, \mathbf v_1, \sigma_1)$, $(\mathbf u_2, \mathbf v_2, \sigma_2)$, … belong together. Column $i$ of $U$, diagonal entry $i$ of $\Sigma$ and row $i$ of $V^T$ make one triple. **Draw a small picture** to show it: "I'm happy if you draw me a picture like this" (Rev 00:43:51).

```
  U (m×m)          Σ (m×n)            Vᵀ (n×n)
 [u1 u2 ..]   [σ1         ]      [ — v1ᵀ — ]
 [ |  |   ]   [    σ2     ]      [ — v2ᵀ — ]
 [ |  |   ]   [       ..  ]      [   ...   ]
```

## 2(c)ii Compute $M$ — the sum of rank-1 pieces — 3.3 SVD (00:14:56–00:19:36); Rev 00:44:51–00:55:43

Don't multiply the three matrices out: "you're not doing yourself a favour". Use

$$M = \sigma_1\,\mathbf u_1\mathbf v_1^T + \sigma_2\,\mathbf u_2\mathbf v_2^T$$

(Rev 00:45:00–00:46:28).

1. Label $\mathbf u_1, \mathbf u_2$ (columns of $U$), $\sigma_1, \sigma_2$, and $\mathbf v_1^T, \mathbf v_2^T$ (rows of $V^T$). **The third column of $U$ doesn't matter**: there are only two singular values, so it is multiplied by zero (Rev 00:47:54).
2. **Keep it exact.** No decimals from the calculator (Rev 00:49:25).
3. **Factor a scalar out of each vector** so that what is left is whole numbers (Rev 00:49:57–00:50:25), e.g. $\mathbf u_1 = \frac{1}{\sqrt2}(0, 1, -1)$.
   - The trick for $-\frac{\sqrt6}{3}$: multiply top and bottom by $\sqrt6$ to get $-\frac{6}{3}\cdot\frac{1}{\sqrt6} = -2\cdot\frac{1}{\sqrt6}$ (Rev 00:51:38–00:52:09).
   - Split roots: $\sqrt6 = \sqrt2\sqrt3$, so $\frac{\sqrt3}{\sqrt2\sqrt6} = \frac12$ (Rev 00:52:51–00:53:06).
4. Each $\mathbf u\mathbf v^T$ is column × row: every entry is just two numbers multiplied (Rev 00:53:52).
5. Add the two matrices, then multiply by the common scalar.

## 2(c)iii Zero a singular value — 3.3 SVD (00:21:42–00:25:07); Rev 00:56:23–01:07:52

1. $\Sigma_1$ = $\Sigma$ with $\sqrt3$ replaced by 0, so the $\sigma_2$ term disappears. **$M_1 = \sigma_1\mathbf u_1\mathbf v_1^T$, the first piece you already computed in (ii)** (Rev 00:58:15–00:59:16).
2. Compute $M - M_1$ entry by entry. Watch the signs: Felix slipped here too (Rev 01:00:27).
3. "Largest absolute value" means ignore the signs (Rev 01:00:50).
4. **Why it is interesting**, in this order (Rev 01:01:37–01:07:45):
   - Zeroing out (usually small) singular values gives a matrix $\tilde M$ that **approximates** $M$.
   - The singular values are ordered $\sigma_1 \ge \sigma_2 \ge \dots$. Each $\mathbf u_i\mathbf v_i^T$ has entries no bigger than 1, because the vectors have length 1. So $\sigma_i$ decides how much each term contributes. If $\sigma_1 = 100$ and a later one is 0.1, the first contributes 1,000 times more.
   - Dropping the small terms removes something like **noise**, and machine-learning algorithms "don't like noise".
   - **The largest absolute value of $M - M_1$ measures how similar $M$ and $M_1$ are: the biggest difference you'd expect from using $M_1$ instead of $M$.** It tells you whether cutting off at that singular value was a good idea.

> [!success]- Sample paper 2(c) answers
> ii. $\frac12\left[\begin{pmatrix}0&0\\-1&1\\1&-1\end{pmatrix} + \begin{pmatrix}-2&-2\\1&1\\1&1\end{pmatrix}\right] = \begin{pmatrix}-1&-1\\0&1\\1&0\end{pmatrix}$.
> iii. $M_1 = \begin{pmatrix}0&0\\-\tfrac12&\tfrac12\\\tfrac12&-\tfrac12\end{pmatrix}$, $M - M_1 = \begin{pmatrix}-1&-1\\\tfrac12&\tfrac12\\\tfrac12&\tfrac12\end{pmatrix}$. The largest absolute value is **1**. It measures how good the approximation $M_1$ is.

---

# Question 3 — Describing data, probability, counting

> [!warning] Always justify (Rev 01:44:09–01:44:44)
> "If there's a very simple binary yes/no… that looks to me like a guess… a guess is not going to get any marks." With only a few choices, the reason is where the marks are.

## 3(a) Time series or cross-sectional — Stats 1.1 (00:09:00–00:12:02); Rev 01:42:31–01:44:09

| Type | Plain words | Cue in the question |
|---|---|---|
| **Time series** | one thing measured at regular times | "from 2010 to 2017", one CEO |
| **Cross-sectional** | many things at **one** point in time | "the 2017…", "of the 500 largest" |

**Write:** the type, then the reason: "same time point, different companies" or "one person over a number of years" (Rev 01:43:02, 01:43:17).

## 3(b) Level of measurement — Stats 1.1 (00:12:02–00:19:30); Rev 01:44:49–01:46:19

Ask three questions in order: Is there an order? (no → nominal). Are the gaps equal and meaningful? (no → ordinal). Is there a true zero? (no → interval, yes → ratio).

**Write** (David's wording): "Ordinal: there is a clear ranking, so it is not just categorical. It is not interval, because the gaps are not obviously equal: one is bigger than the other, but you don't know by how much."

## 3(c) Box plot and shape — Stats 1.3 (00:28:20–00:31:55); Rev 01:46:19–01:51:14

"The keyword is **sketch**": no ruler, no precise drawing (Rev 01:46:28–01:46:40).

1. Draw an x-axis and **label it** (e.g. "Score").
2. Mark the five numbers: min, $Q_1$, $Q_2$ (median), $Q_3$, max.
3. Box from $Q_1$ to $Q_3$, a line at the median, whiskers out to min and max.
4. **Make sure the median is moved over far enough**: "the only key thing" (Rev 01:50:21).
5. State the shape **with the reason**.

| Median sits… | Shape |
|---|---|
| to the **right** of the centre (the left part is longer) | skewed **left** |
| in the middle | symmetric |
| to the **left** of the centre (the right part is longer) | skewed **right** |

"People often get it the other way around" (Rev 01:49:34). The lecture's version: "if it's skewed left, the box moves to the right" (Stats 1.3, 00:28:20).

```text
Score
   |--------------[-----------------|--------]-----------|
   42             61                77       85          96
```

> [!success]- Sample paper 3(a)–(c) answers
> (a) 1 cross-sectional: same time point, different companies. 2 time series: one CEO over several years. (b) Ordinal: clear ranking, gaps not equal. (c) The sketch above; **skewed left, because the median is to the right** ($Q_2 - Q_1 = 16$ vs $Q_3 - Q_2 = 8$).

## 3(d) Bayes, with "given" reversed — Stats Sec 2.4 (00:00:03–00:09:17); Rev 01:51:19–01:57:05

12 marks. "The whole essence of these problems is to write it down and say what is actually happening" (Rev 01:52:10).

1. **Spot it:** "given that…" asked the other way round from the information = conditional probability, so think Bayes (Rev 01:51:43–01:52:05).
2. **Write every given fact as a probability**, and get the direction right (Rev 01:53:16–01:53:50):
   $P(A) = 0.5$, $P(B) = 0.5$, $P(D) = 4/100$, $P(D \mid A) = 6/100$.
3. **Write what is asked:** $P(A \mid D)$.
4. **The formula.** $P(D)$ is given here, so the short form works (Rev 01:54:23):
   $$P(A\mid D) = \frac{P(D\mid A)\,P(A)}{P(D)}$$
   If $P(D)$ isn't given, use the full version on the formula sheet. Its bottom line is $P(D\mid A)P(A) + P(D\mid A')P(A')$.
5. **Plug in and simplify with fractions**, as David did (Rev 01:55:20): $\frac{6}{100}\times\frac12 = \frac{3}{100}$, and dividing by $\frac{4}{100}$ means multiplying by $\frac{100}{4}$, which gives $\frac34$.

A **contingency table** is also a valid method. David "strongly recommends" knowing contingency tables, because they underpin joint, marginal and conditional probability (Rev 01:56:01–01:56:42).

**Lecture example (pregnancy test, Sec 2.4, 00:07:20):** $P(B\mid A) = \frac{0.96\times0.1}{0.96\times0.1 + 0.05\times0.9} = \frac{0.096}{0.141} = 0.6809$.

## 3(e) Counting — Stats Sec 2.4 (00:14:37–00:20:48); Rev 01:57:15–01:59:18

One box per character, the number of choices in each box, then multiply. Leaving it as $26\times26\times26\times10\times10\times10$ is accepted (Rev 01:58:00).

Use $_nP_r$ or $_nC_r$ only when you **choose $r$ of $n$ without repeats** (Sec 2.4, 00:18:46). Number plates allow repeats.

> [!success]- Sample paper 3(d)–(e) answers
> (d) $P(A\mid D) = \frac{(6/100)(0.5)}{4/100} = \frac34$. (e) $26^3\times10^3 = 17{,}576{,}000$.

---

# Question 4 — Distributions, sampling, testing, regression

The method for every part of Q4 (Rev 02:03:35): **read what is asked, decide which situation it is, find the formula on the sheet, substitute.**

## 4(a) Binomial: expected number and standard deviation — Stats Sec 3.1 (00:19:44–00:27:00); Rev 01:59:49–02:03:43

1. **Name the distribution and say why:** "This is a binomial problem": a fixed number of customers, each one pays by Amex or doesn't, with the same chance (Rev 02:00:16–02:00:45).
2. **Parameters:** success probability $\pi = 20/100$, number of trials $n = 10$.
3. From the sheet: mean $= n\pi$ (the **expected number**), SD $= \sqrt{n\pi(1-\pi)}$. The $\pi$ is just notation for the success probability, not 3.14 (Rev 02:01:40).
4. Work the square root out to a decimal. The recording is garbled about whether $\sqrt{1.6}$ alone is accepted (Rev 02:03:20), so give $\approx 1.265$ as well.

## 4(b) Standard error and the 90% range — Stats Sec 3.3 (00:08:53–00:14:00); Rev 02:03:54–02:08:28

i. **Standard error** from the sheet: $\sigma_{\bar x} = \sigma/\sqrt n$.

ii. **Where will the sample mean fall, with 90% probability?**
1. The sample mean is normal, so use the **"Middle Area" z table on page 2 of the formula sheet**. Middle area .90 → $z = 1.645$ (Rev 02:06:01–02:06:33).
2. Interval $= \mu \pm z\,\sigma_{\bar x}$.
3. Say what it means: "every time you take 16 samples and average them, the average will differ, but 90% of the time it will be within that range" (Rev 02:08:10–02:08:28).

**Formula sheet, page 2 (z table):**

| $z$ | Right tail area | Middle area |
|---|---|---|
| 0.675 | .25 | .50 |
| 1.282 | .10 | .80 |
| 1.645 | .05 | .90 |
| 1.960 | .025 | .95 |
| 2.326 | .01 | .98 |
| 2.576 | .005 | .99 |

**Lecture example (Diet Coke, Sec 3.3, 00:14:00):** $505 \pm 1.96\times\frac{1.2}{\sqrt4} = 505 \pm 1.176$, giving $[503.8, 506.2]$.

> [!success]- Sample paper 4(a)–(b) answers
> (a) Binomial, $n = 10$, $\pi = 0.2$. Expected number $= 10\times0.2 = 2$. SD $= \sqrt{10\times0.2\times0.8} = \sqrt{1.6} \approx 1.265$.
> (b) i. $1.25/\sqrt{16} = 1.25/4 = 0.3125$ mpg. ii. $27.0 \pm 1.645\times0.3125 = 27.0 \pm 0.514$, so $[26.49, 27.51]$ mpg.

## 4(c) How many Type I errors? — Stats Sec 4.1 (00:09:31–00:12:21); Rev 02:08:37–02:10:46

Copy the sheet's definition: $\alpha = P(\text{reject } H_0 \mid H_0 \text{ true})$. That is exactly the situation in the question. Expected count $= \alpha\times$ number of tests. **Write the definition down as well as the number**: "we can say a bit more" (Rev 02:09:59–02:10:23).

**Formula sheet, page 2 (critical values):**

| $\alpha$ | Left-tailed | Two-tailed | Right-tailed |
|---|---|---|---|
| .10 | $-1.282$ | $\pm1.645$ | $+1.282$ |
| .05 | $-1.645$ | $\pm1.960$ | $+1.645$ |
| .01 | $-2.326$ | $\pm2.576$ | $+2.326$ |

## 4(d) Reading a fitted regression line — Stats Sec 4.3 (00:10:26–00:16:15); Rev 02:10:52–02:15:23

| Part | What to write | Rev |
|---|---|---|
| i. Slope (the gradient) | "For every increase of 1 MHz in microprocessor speed, the power dissipation increases by 0.032 W." Use the **units** from the question | 02:11:15–02:12:17 |
| ii. Prediction | substitute into the line, **with units** | 02:12:26–02:13:30 |
| iii. Is the intercept meaningful? | say what it means: at $x = 0$, $\hat y = 15.73$ W. Then judge: a 0 MHz processor is a broken machine, and 0 lies outside the data. Either verdict earns marks if it is sensible and shows you know what the intercept is. A **negative** intercept here would be "completely nonsensical" | 02:13:37–02:15:23 |

**Lecture example (Sec 4.3, 00:11:29):** Rent $= 150 + 1.05\,$SqFt: each extra square foot adds \$1.05 to monthly rent. The \$150 at 0 sq ft isn't meaningful: "you wouldn't be renting a room which has no space" (00:12:07).

> [!success]- Sample paper 4(c)–(d) answers
> (c) $\alpha$ is the probability of a Type I error, so $0.05\times1000 = 50$.
> (d) i. Each extra 1 MHz adds 0.032 W of power dissipation. ii. $15.73 + 0.032\times3000 = 111.73$ W. iii. Not really: zero processor speed is unlikely for a working computer, and it is outside the data.

---

# The rest of the formula sheet: where to find it

These did not come up on the sample paper but are on the sheet, so they can come up. Each row points to the full note.

| Formula | One-line use | Note and lecture |
|---|---|---|
| Mean, median, mode; how they move with skew | centre | [[21 Numerical summaries]] Parts 2–4 (Stats 1.3, 00:02:45) |
| Geometric mean, growth rate $\left(\frac{x_n}{x_1}\right)^{1/(n-1)} - 1$ | average growth per period | Part 5 (00:08:00) |
| Range, midrange $\frac{x_{max}+x_{min}}{2}$ | quick spread and centre | Parts 6–7 (00:10:20) |
| Variance, SD (population ÷ $n$, sample ÷ $n-1$), CV $= 100\,s/\bar x$ | spread; CV compares spreads on different scales | Part 8 (00:13:55) |
| $z = \frac{x-\mu}{\sigma}$ | how many SDs from the mean | Part 10 (00:21:16) |
| Quartiles, IQR, fences, midhinge $\frac{Q_1+Q_3}{2}$ | spread, outliers | Parts 12–13 (00:25:00) |
| Covariance, correlation $r$ | two variables together | Part 14 (00:32:00) |
| Weighted mean, grouped mean | data with weights or in bins | Part 15 (00:35:20) |
| Mean absolute deviation | spread | not in the recordings I have: use the sheet's formula |
| Addition, conditional, multiplication laws, odds | probability rules | [[24 Rules of probability]] (Sec 2.2) |
| Contingency tables (recommended in Rev 01:56:28) | joint, marginal, conditional | [[25 Contingency tables and tree diagrams]] (Sec 2.3) |
| $E(X) = \sum xP(x)$, $Var(X) = \sum(x-\mu)^2P(x)$ | discrete random variable | [[28 Discrete distributions]] Parts 5–6 (Sec 3.1, 00:08:04) |
| Discrete uniform (with the $+1$) | equally likely whole numbers | Part 7 (00:13:15) |
| Continuous uniform (no $+1$), normal | areas under curves | [[29 Continuous distributions]] (Sec 3.2) |
| $z_{calc} = \frac{\bar x-\mu_0}{\sigma/\sqrt n}$ with the critical-value table | test a mean, $\sigma$ known | [[32 Hypothesis test worked example]] (Sec 4.2, 00:01:33) |
| $t_{calc} = r\sqrt{\frac{n-2}{1-r^2}}$, d.f. $= n-2$ | is a correlation real? | [[33 Correlation test and simple regression]] Part 3 (Sec 4.3, 00:04:08) |
| $b_1 = \frac{SS_{xy}}{SS_{xx}}$, $b_0 = \bar y - b_1\bar x$ | fit the line | Part 8 (00:16:15) |
| $R^2 = 1 - \frac{SSE}{SST}$ | share of variation explained | Part 10 (00:24:57) |

> [!warning] Common slips
> - Copying the formula or matrix wrong from the paper: Felix did it live (Rev 00:16:04). Check what you copied.
> - $\to$ is false **only** for $1\to0$. Read the left letter first.
> - Two's complement: flip **and add one**.
> - IEEE: the leading 1 is **not** stored. State your bias.
> - Matrix product: row of the **left** matrix · column of the matrix **above**. Use big minus signs.
> - SVD: the right singular vectors are the columns of $V$ = the **rows** of $V^T$. Describe the general case. Keep the roots exact.
> - 2(b): only write down $D$. It's 3 marks.
> - Any choice question: one answer without a reason is marked as a guess.
> - Box plot: label the axis; skewed **left** when the median is to the **right**.
> - Bayes: write each given as $P(\cdot\mid\cdot)$ with the direction right before using the formula.
> - Binomial SD: $\sqrt{n\pi(1-\pi)}$, worked out to a decimal.
> - 90% → 1.645 and 95% → 1.96, from the sheet's Middle Area column.
> - Regression: units on the slope and the prediction; the intercept needs a judgement **and** a reason.

## Practice

The sample paper is the practice: work each question by hand in [[Worksheet sample exam]] before opening the answer callouts above.

## Next

[[Worksheet sample exam]]. Then the formula-sheet items in the last table, if there is time.
