---
topic: "BUCI091H7 | Review of 43 Complete exam guide"
lecture: "BUCI091H7 recordings, revision session and local question references below"
review_record: "pi | 6a54700d-3145-42ce-bcf0-5c5880b386b0 | reviewer | cloud | openai-codex/gpt-6.2-sol | review | prose | gate: none | 1 round | read-only | findings checked in selected source passages"
scope: "Guide 01–34, contents and card. Targeted passages across 27 teaching transcripts plus Revision. Original past-paper PDFs not available in the repo."
---

# 01 Replace an implication or XOR

**Guide 03–04 · Logic 4.1, 00:20:48 and 00:26:26; Logic 4.2, 00:07:41**

If you see an arrow, put your finger on the part to its **left**. Negate that entire part. Replace the arrow with OR. Copy the right side unchanged. P and Q below can each stand for a whole bracket.

| As written | Write instead | What has to be true? |
|---|---|---|
| $P\to Q$ | $\neg P\lor Q$ | P is false, or Q is true, or both. |
| $P\oplus Q$ | $(P\land\neg Q)\lor(\neg P\land Q)$ | Exactly one side is true. |

**Do not confuse the two.** When both inputs are 1, implication gives 1 and XOR gives 0. One such row proves two formulas differ (Logic 4.1, 00:21:39).

## The left side already has a NOT

**Practice paper, Logic Q4, expression γ · Logic 4.2, 00:07:26, 00:14:29, 00:32:12**

| What you do | What stays on the page |
|---|---|
| Copy the question. | $(\neg b\to\neg a)\lor\neg(c\lor d)$ |
| The left side is $\neg b$. Negate it as a unit. | $(\neg(\neg b)\lor\neg a)\lor\neg(c\lor d)$ |
| Cancel the two NOTs on b. | $(b\lor\neg a)\lor\neg(c\lor d)$ |
| Push the last NOT inside. OR becomes AND. | $b\lor\neg a\lor(\neg c\land\neg d)$ |

The NOT on a did not move. Only the left input of the arrow acquired a new NOT.

**Same question, expression β.** Its XOR has inputs $\neg b$ and $\neg d$. Preserve both NOTs when you substitute.

$$\neg b\oplus\neg d=(\neg b\land\neg\neg d)\lor(\neg\neg b\land\neg d)$$

After cancelling pairs and putting the rest of β back, you get $c\lor\neg b\lor(\neg b\land d)\lor(b\land\neg d)$.

## Where do I stop?

**Logic 4.2, 00:19:34, 00:29:55–00:34:19; Revision 00:08:23**

- **Is it DNF as written?** Judge the original. A single AND group counts. An OR of single letters counts. An arrow or XOR does not.
- **Convert to DNF.** Remove arrows and XOR, push NOTs in, cancel pairs, distribute AND over OR. Practice 12, Q11: $(P\lor Q)\land R=(P\land R)\lor(Q\land R)$.
- **Full DNF.** Use one AND group per true row, including every letter. Negate the 0s. Join groups with OR. **Consistency** asks a different question: AND the whole formulas and see if any row works.

---

# 02 Binary without guessing the direction

**Guide 05–07 · Numbers Part 1, 00:13:52; Part 2, 00:16:09 and 00:17:43**

## Convert 6.375 to binary

**Practice 16, Q9.** Split at the point. For 6, keep the remainder and divide the quotient again. For 0.375, keep the whole bit and double the remaining fraction.

| Whole part: divide | Remainder | Fractional part: double | Whole bit |
|---|---|---|---|
| $6=2(3)+0$ | 0 | $0.375(2)=0.75$ | 0 |
| $3=2(1)+1$ | 1 | $0.75(2)=1.5$ | 1 |
| $1=2(0)+1$ | 1 | $0.5(2)=1$ | 1 |
| Read **up** | **110** | Read **down** | **011** |

**Answer: $110.011_2$.** The first whole-number remainder belongs in the ones place next to the point. The first fractional bit goes just to the right of the point.

## Borrow through several zeros

**Numbers Part 1, 00:20:49 · Lecture subtraction, 8 minus 5**

```text
Place value              8   4   2   1
Start                    1   0   0   0
Lend the eight           0   2   0   0
Pass on one four         0   1   2   0
Pass on one two          0   1   1   2
Subtract                 0   1   0   1
                         -------------
Answer                   0   0   1   1
```

The temporary 2s are working marks. Each column that passes the borrow along receives two units, lends one and keeps one.

## Signed subtraction by addition

**Numbers Part 2, 00:05:55 and 00:10:03 · Practice 16, Q4**

For $6-3$ in four-bit two’s complement, change **3** into −3. Flip 0011 to 1100 and add one to get 1101. Then add 0110 and 1101. You get 1 0011. Keep the four low bits: **0011, or 3**.

**IEEE 754 · Part 3, 00:02:45, 00:04:08 and 00:12:41.** To normalise, moving the point left gives a positive exponent; moving it right gives a negative one. Store $e+127$ and decode by subtracting 127. In the sample’s $1/7$ example the discarded part is more than halfway to the next value, so the nearest choice is up. The lecture mentions other rounding modes too. A worked relative-error calculation is not in the recordings checked.

---

# 03 Vectors, products and inverses

**Guide 08–13 · Revision 00:23:52–00:26:43 · Sample 2(a)ii**

## Do I add the extra vector first?

For Ax + b, the matrix takes three numbers in and produces two. The extra vector has two entries. It belongs with the **output**. Keep it outside the dot products.

```text
                       x
                    [ −3 ]
                    [ −1 ]
                    [  3 ]
                    ──────
     [  3   3  −3 ] [ −21 ]       [ 1 ]       [ −20 ]
     [ −2   2  −3 ] [  −5 ]   +   [ 0 ]   =   [  −5 ]
                        Ax           b           Ax + b
```

Top row: $3(-3)+3(-1)+(-3)(3)=-21$. Bottom row: $(-2)(-3)+2(-1)+(-3)(3)=6-2-9=-5$. The first multiplication on the bottom row gives **positive** 6.

## When the question asks about columns

**LA 1.3, 00:24:46–00:27:30 · Worksheet matrix times vector**

The input $(4,2)$ means take four copies of column 1 and two copies of column 2. The result is the same as the row method on guide page 09.

```text
     [ 2 ]       [  1 ]      [ 8 ]     [  2 ]     [ 10 ]
 4 × [ 0 ] + 2 × [  3 ]  =   [ 0 ]  +  [  6 ]  =  [  6 ]
     [ 1 ]       [ −1 ]      [ 4 ]     [ −2 ]     [  2 ]
```

**LA 1.1, 00:18:05; LA 1.2, 00:22:09.** You can pull a scale factor outside a dot product, and distribute a dot product over a sum. In Practice 02, Q6, the cosine is $12/(4\times6)=0.5$. For the **angle**, use inverse cosine in degrees: arccos(0.5) = 60°. Stop at the cosine only if that is what the question asks for.

## What if the first numbers are different?

**LA 2.1, 00:25:14 · Worksheet 3×3 elimination**. Below 3 sits 6. Ask “3 times what gives 6?” Subtract twice row 1 from row 2, including the right side.

```text
Row 2             6   −1    1 │ 3
Twice row 1       6    2    4 │ 6
Difference        0   −3   −3 │−3
```

**LA 3.1, 00:26:05–00:27:28.** If a 2 × 2 shortcut is allowed, for rows $(a,b),(c,d)$ compute $ad-cb$. Zero means no inverse. Otherwise swap a and d, negate b and c, then divide every entry by $ad-cb$. If asked for the augmented method, use page 13 instead.

---

# 04 Which decomposition task is this?

**Guide 14–17 · LA 2.3, 00:09:32; LA 3.2, 00:07:32–00:12:59; Revision 00:27:06–00:32:28**

| Given or requested | What to do |
|---|---|
| The vectors are given | Compute each $Av$. Find the same multiplier across its entries. Keep each vector paired with that number. |
| Write down D only | Put the eigenvalues on the diagonal in the order of the columns of P. Everything else is zero. Stop. |
| Rebuild A from the decomposition | Multiply $PD$ first, scaling each column by its partner. Multiply the result by $P^{-1}$ using page 10. |
| Does A have a spectral decomposition? | Compare opposite entries across the diagonal of A. For real symmetric A, choose an orthonormal eigenbasis. Only an orthogonal P lets you replace its inverse by its transpose. |

**Practice paper, eigenvectors Task 2.** The entries at row 1 column 2 and row 2 column 1 are −20 and −2. A is not symmetric. A non-unit column in the supplied P alone would not settle whether a different P could work.

## Given σ, recover the missing singular vector

**LA 3.3, 00:02:11–00:03:46 and 00:20:30–00:21:41 · Practice SVD Task 3, second pair**

```text
                      v₂
                    [ 0 ]
                    [ 1 ]
                    ─────
       [ 0  −1 ]    [ −1 ]             [ −1/√10 ]
   A = [ 1   0 ]    [  0 ]  ÷ √10  =   [    0   ]  = u₂
       [ 0   3 ]    [  3 ]             [  3/√10 ]
```

Here $Av_2=\sigma_2u_2$. Divide the output by $\sqrt{10}$, not by 10. In the other direction the recorded equation is $A^Tu=\sigma v$. With non-zero σ, the corresponding vector is $v=(A^Tu)/\sigma$. The recording works the first direction; the second is the other defining equation rearranged. Do not divide by zero.

**Starting with the Gram matrix** (LA 3.3, 00:05:22 and 00:19:36). In this question $A^TA$ is diagonal with entries 1 and 10. Its unit eigenvectors give the right vectors, here $(1,0)$ and $(0,1)$. Square roots give the paired singular values, 1 and $\sqrt{10}$. There are two diagonal positions for this 3 × 2 matrix. For this compact product put the two u vectors in a 3 × 2 matrix, the paired values on a 2 × 2 diagonal, and the two v vectors as rows of the last 2 × 2 matrix. The full U has an extra column. The recording skips how to complete that basis.

**Compression or a specified deletion?** LA 3.3, 00:21:42; Revision 01:06:26. For compression keep the larger values. If the question says “set the second value to zero”, remove the second term even if it is larger. Check which task you were given.

---

# 05 Price bands, averages and histograms

**Guide 18–22 · Stats 1.1, 00:14:13–00:18:57; Stats 1.3, 00:05:31–00:07:15 and 00:36:36–00:37:24**

## What do the numbers in the table mean?

| What is recorded? | What can you calculate? |
|---|---|
| Exact values with counts | Multiply each value by its count. Divide the sum by the number of observations. |
| Ordered bands, with no individual prices | Find the most frequent band. Count along the ordered bands to locate the middle observation or observations. The exact mean price is unknown. |
| Codes that stand for categories | A code identifies a label. Arithmetic on the codes does not give an average price. |

**Recorded frequency example.** Three 10s and four 8s give $(3\times10+4\times8)/7=62/7\approx8.86$. You know the actual value of each observation here.

**Correction to page 20.** The recording works with repeated values, not interval midpoints. I did not find a worked midpoint-estimation procedure in the recordings. Do not report an exact mean from bands. If the two middle ranks fall in different categories, identify both positions rather than averaging their labels.

**Practice 21, Q2.** In 10, 10, 11, 12, 13, 13, the highest frequency is two. Both 10 and 13 are modes. When every value is unique there is no single most frequent value.

## Choose the intervals before counting

**Stats 1.2, 00:08:28–00:12:13 · Practice 20, Q4 and Q6**

The smallest value is 3, the largest is 47. You want five bins.

| Step | Working |
|---|---|
| Find the range and rough width. | $47-3=44$, then $44/5=8.8$. |
| Pick a convenient width that covers the data. | Width 10, starting at 0 and ending at 50. |
| Use each boundary once. | 0 to under 10, 10 to under 20, and so on. A 30 belongs in the fourth bin. |
| Count all the observations. | Q6 gives 3, 9, 5, 2. They sum to 19, not the stated 20. One observation is unaccounted for. |

**Frequency polygon** (00:18:21). Plot the frequency at each midpoint, join the points, and add a zero at each end.

**Two wording corrections.** Stats 1.1, 00:15:49: Fahrenheit has meaningful differences, but 60°F does not mean twice as hot as 30°F. Weight has a meaningful zero. Revision 01:42:55: the time series is **annual CEO compensation at the same company**, 2010–2017. It need not be the same individual.

---

# 06 Use a conditional probability to fill a blank

**Guide 24 and 34 · Stats 2.2, 00:13:12 and Stats 2.3, 00:02:32, 00:05:30–00:06:26**

The café table on page 34 uses subtraction. Here the missing count comes from a **given probability**. This is the lecture’s MBA example with entries covered up, not a reconstruction of the January paper.

## Which total belongs underneath?

Of the executive graduates, $15/37$ have high engagement. There are 37 executive graduates. Start by looking at that row alone.

| MBA programme | Low | Medium | High | Total |
|---|---|---|---|---|
| Full time | 210 | 20 | 5 | 235 |
| Part time | 64 | 17 | ? | ? |
| Executive | ? | 16 | ? | 37 |
| Total | ? | 53 | 27 | 360 |

**Read the words after “given”.** In $P(\text{high}\mid\text{executive})$, only executives are eligible. The denominator is **37**, not the high column’s 27 and not the grand total of 360.

| Find this cell | What calculation fills it? | Count |
|---|---|---|
| Executive and high | $37(15/37)$ | **15** |
| Executive and low | $37-16-15$ | **6** |
| Part time and high | $27-5-15$ | **7** |
| Part-time total | $64+17+7$ | **88** |
| Low total | $210+64+6$ | **280** |

**Reverse the question.** Given high engagement, what share are executive graduates? Keep the same cell, 15. Now use the high column. The answer is $15/27$, not $15/37$.

## When can I stop?

Suppose you know only the executive row total, 37, and the medium count, 16. Low and high together must make **21**. That does not tell you how to split 21. Write what is fixed and leave the individual cells unresolved unless another condition determines them.

## Test independence from the table

**Stats 2.2, 00:17:14 and 00:18:49 · Practice 25, Q12**

In the café question, $P(\text{coffee})=60/100$ and $P(\text{morning})=60/100$. If the events were independent, both would occur with probability $0.6(0.6)=0.36$. The actual joint share is $45/100=0.45$. The two numbers differ, so the events are not independent.

---

# 07 Counts, tails and percentages

**Guide 26–31 · Stats 3.1, 00:27:06–00:30:28**

## Does the boundary count?

Use the four-patient question on page 27. Let X count uninsured patients. The running total $F(k)$ includes k. In this example $F(1)=0.8192$ and $F(2)=0.9728$.

| Wording | Keep these counts | Probability |
|---|---|---|
| Fewer than 2 | 0, 1 | $F(1)=0.8192$ |
| At most 2 | 0, 1, 2 | $F(2)=0.9728$ |
| More than 2 | 3, 4 | $1-F(2)=0.0272$ |
| At least 2 | 2, 3, 4 | $1-F(1)=0.1808$ |
| Anything except 2 | 0, 1, 3, 4 | $1-0.1536=0.8464$ |

## Is it the middle 90% or the 90th percentile?

**Stats 3.2, 00:15:45–00:19:16 and 00:21:37; Revision 02:05:41–02:07:50 · F2**

| What is shaded? | What remains on the right? | Which z? |
|---|---|---|
| Middle 90% | 5% on each side | Two cut-offs, −1.645 and 1.645 |
| Lowest 90% | 10% on the right | One cut-off, 1.282 |

**Practice 29, Q8.** Scores have mean 70 and standard deviation 10. The 90th percentile is $70+1.282(10)=82.82$. For the middle 90% of sample means in the fuel question, use **1.645** and the **standard error** instead. See page 29.

## The table starts at zero. Do I add half?

**Stats 3.2, 00:16:31–00:17:28, 00:19:51–00:21:37 · Practice 29, Q9**

John’s $z=1.57$ is above the mean. A table giving the area **from zero** shows 0.4418. For the share below John, include the left half: $0.5+0.4418=0.9418$. A table giving the area **from the far left** already shows 0.9418. Do not add half twice. F2 has selected cut-offs only.

**Tests** (Stats 4.1, 00:15:43–00:19:58; Revision 02:09:11). For a one-sided test use the boundary value of the null in the calculation. In Sample 4(c), the question gives the Type I rate as 0.05. The expected count is $1000(0.05)=50$.

**Sample means** (Stats 3.3, 00:11:07). The central limit discussion assumes a population with a finite mean and standard deviation. The rule of thumb about 30 observations concerns the distribution of the mean, not the shape of the raw data.

---

# 08 From a fitted line to its R²

**Guide 32–33 · Stats 4.3, 00:19:44–00:22:42 and 00:24:57–00:29:49 · Practice 33, Q5 and Q9**

Page 33 gives the fitted line $\hat y=2.2+0.6x$. The mean of the observed y values is 4. How do you get the totals **2.4** and **6** if the question gives only the pairs?

## Work across one row first

For $x=1$ the observed value is 2. The line predicts $2.2+0.6(1)=2.8$. The residual is **observed minus predicted**, $2-2.8=-0.8$. Squaring it gives 0.64. Compare the same observation with the mean: $(2-4)^2=4$.

| x | y | Predicted | Residual | Residual squared | $(y-4)^2$ |
|---|---|---|---|---|---|
| 1 | 2 | 2.8 | −0.8 | 0.64 | 4 |
| 2 | 4 | 3.4 | 0.6 | 0.36 | 0 |
| 3 | 5 | 4.0 | 1.0 | 1.00 | 1 |
| 4 | 4 | 4.6 | −0.6 | 0.36 | 0 |
| 5 | 5 | 5.2 | −0.2 | 0.04 | 1 |
| Sum | | | | **SSE = 2.40** | **SST = 6** |

$$R^2=1-\frac{2.4}{6}=0.60$$

**Answer:** the fitted line explains 60% of the observed variation in y. If you only have a picture, the closer the points lie to the line, the better the fit looks. I found no worked procedure in the recordings for getting an exact numerical $R^2$ from a sketch alone.

## Three answers that need different evidence

**Stats 4.3, 00:09:40, 00:13:50; Revision 02:13:37–02:14:36**

- **How strong?** Use the magnitude of r. **Significant?** Use the test on page 32. With enough data even a small correlation can be significant.
- **Does one variable cause the other?** A fitted prediction alone does not establish cause.
- **Is the intercept meaningful?** In the processor question it predicts 15.73 W at 0 MHz. Zero is not a realistic speed for a working processor. The recording does not supply the observed range, so do not claim to know its limits.

> [!warning] Questions still missing a recorded method
> Minimum-gate circuits, IEEE relative error and solving a rejection question for sample size. The January checklist identifies the sample-size item but does not supply a worked solution.
