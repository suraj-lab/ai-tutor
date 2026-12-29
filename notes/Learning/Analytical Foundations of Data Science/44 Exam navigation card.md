---
topic: "BUCI091H7 | Two-hour exam navigation card"
lecture: "See the lecture timestamps in each linked section of 43 Complete exam guide. Timing is a suggested plan."
---

# Front · Logic and matrices

Match the wording, then go to the bold page in guide 43. Use the topic if the exam changes the question order. Tap a page to open the matching section in [[43 Complete exam guide]].

**Suggested timing · hours:minutes**

| Clock | Read paper | Finish Q1 | Finish Q2 | Finish Q3 | Finish Q4 | Check ends |
| --- | --- | --- | --- | --- | --- | --- |
| Elapsed | 0:05 | 0:26 | 0:58 | 1:24 | 1:50 | 2:00 |
| Left | 1:55 | 1:34 | 1:02 | 0:36 | 0:10 | 0:00 |

## 🟦 Q1 · Logic and binary · Tab at 03 · 21 min

| Question wording | Guide | What to check |
| --- | --- | --- |
| Satisfying assignments or equivalent statements | **[[43 Complete exam guide#03 Truth tables\|03]]** | Read the true rows, or compare both final columns. |
| If … then, either … or, XOR | **[[43 Complete exam guide#03 Truth tables\|03]]** | An implication fails only for true → false. |
| Simplify, decide DNF, write full DNF | **[[43 Complete exam guide#04 Boolean laws and DNF\|04]]** | Full DNF: every variable in each true row. |
| Positive binary, decimal, add or subtract | **[[43 Complete exam guide#05 Binary arithmetic\|05]]** | Check the width. Borrowed 1 becomes 2 on the right. |
| Signed word, two’s complement, overflow | **[[43 Complete exam guide#06 Signed numbers and fractions\|06]]** | Read the encoding before treating a leading 1 as negative. |
| Decimal fraction into binary | **[[43 Complete exam guide#06 Signed numbers and fractions\|06]]** | Read the whole bits from the doubling table top to bottom. |
| IEEE 754, single precision, repeating bits | **[[43 Complete exam guide#07 IEEE 754\|07]]** | 1 sign, 8 exponent, 23 fraction. Bias 127. |

## 🟩 Q2 · Linear algebra · Tab at 08 · 32 min

| Question wording | Guide | What to check |
| --- | --- | --- |
| Distance, angle, dot product | **[[43 Complete exam guide#08 Vectors and geometry\|08]]** | Distance: subtract first. Angle: use the original vectors. |
| Add, scale, transpose or compute Ax | **[[43 Complete exam guide#09 Matrices and vectors\|09]]** | For Ax, each row gives one answer. |
| Compute AB or a chain of products | **[[43 Complete exam guide#10 Matrix products\|10]]** | Inside sizes match. Keep the matrix order. |
| Eliminate or use back substitution | **[[43 Complete exam guide#11 Systems of equations\|11]]** | For a staircase, start at the bottom. |
| Gauss–Jordan, pivots, all solutions | **[[43 Complete exam guide#12 Gauss–Jordan\|12]]** | Include the right side. Check for a contradiction first. |
| Explain or calculate the inverse of P | **[[43 Complete exam guide#13 Inverses\|13]]** | Start with P beside I. Finish with I beside P⁻¹. |
| Given a vector, find its eigenvalue | **[[43 Complete exam guide#14 Eigenvectors and eigenvalues\|14]]** | What single multiplier takes v to Av? |
| Given an eigenvalue, find the vectors | **[[43 Complete exam guide#14 Eigenvectors and eigenvalues\|14]]** | Subtract λ only on the diagonal. Exclude the zero vector. |
| Build P and D, compute A⁵, spectral form | **[[43 Complete exam guide#15 Eigendecomposition and powers\|15]]** | Match each column of P to the same position in D. |
| SVD dimensions or a missing σ | **[[43 Complete exam guide#16 Singular values and SVD\|16]]** | Both relationships: Av = σu and Aᵀu = σv. |
| Rebuild M, largest change, compression | **[[43 Complete exam guide#17 Rebuild or approximate a matrix\|17]]** | Keep the scale factor on the dropped term. |

> [!tip] Before you turn over
> Check the signs, brackets and bit widths. If the question says “in general”, describe the general case as well as the example.

---

# Back · Data and statistics

F1 and F2 mean pages 1 and 2 of Commonly Used Formulas. The bold number always refers to guide 43. Tap a page to open the matching section in [[43 Complete exam guide]].

**Suggested timing · hours:minutes**

| Clock | Read paper | Finish Q1 | Finish Q2 | Finish Q3 | Finish Q4 | Check ends |
| --- | --- | --- | --- | --- | --- | --- |
| Elapsed | 0:05 | 0:26 | 0:58 | 1:24 | 1:50 | 2:00 |
| Left | 1:55 | 1:34 | 1:02 | 0:36 | 0:10 | 0:00 |

## 🟨 Q3 · Data and probability · Tab at 18 · 26 min

| Question wording | Guide | What to check | Sheet |
| --- | --- | --- | --- |
| Data type, measurement level, time series | **[[43 Complete exam guide#18 Classify the data\|18]]** | Give both labels and a reason for each. | — |
| Graph, histogram, cumulative frequency | **[[43 Complete exam guide#19 Graphs and frequency tables\|19]]** | Count a boundary value in one bin only. | — |
| Mean, median, mode, weights, growth | **[[43 Complete exam guide#20 Averages\|20]]** | Check whether averaging the values makes sense. | F1 |
| Variance, standard deviation, z-score | **[[43 Complete exam guide#21 Spread and unusual values\|21]]** | Sample variance divides by n − 1. Population uses N. | F1 |
| Box plot, IQR, outliers, skew | **[[43 Complete exam guide#22 Quartiles and box plots\|22]]** | Name the longer tail. IQR = Q₃ − Q₁. | F1 |
| Or, and, neither, odds, independence | **[[43 Complete exam guide#23 Probability rules\|23]]** | For “or”, subtract the overlap once. | F1 |
| Given that, joint probability, tree | **[[43 Complete exam guide#24 Tables and trees\|24]]** | Use the group after “given” as the denominator. | F1 |
| Fill in a table, check independence | **[[43 Complete exam guide#34 Complete a table and check your answers\|34]]** | See the café example. Compare conditional and overall shares. | F1 |
| Reverse a conditional probability | **[[43 Complete exam guide#25 Bayes and counting\|25]]** | Count all routes to the observed result in the denominator. | F1 |
| Permutations, combinations, labels | **[[43 Complete exam guide#25 Bayes and counting\|25]]** | Would swapping two choices count as a new outcome? | F1 |

**Missing entries?** The worked table is on page **34**, at the end of the guide.

## 🟥 Q4 · Distributions, tests and lines · Tab at 26 · 26 min

| Question wording | Guide | What to check | Sheet |
| --- | --- | --- | --- |
| CDF, expected value, discrete uniform | **[[43 Complete exam guide#26 Discrete distributions\|26]]** | A CDF is a running total. It cannot fall. | F1 |
| Binomial, exactly, at least, at most | **[[43 Complete exam guide#27 Binomial questions\|27]]** | “At least 2” includes 2. Remove only 0 and 1. | F2 |
| Continuous uniform or normal area | **[[43 Complete exam guide#28 Continuous distributions\|28]]** | Shade the region. A middle area leaves two tails. | F2 |
| Sample mean, standard error, 90% range | **[[43 Complete exam guide#29 Sampling and estimation\|29]]** | For a mean use σ/√n. Middle 90% gives z = 1.645. | F2 |
| State hypotheses, tails, errors, power | **[[43 Complete exam guide#30 Hypotheses and errors\|30]]** | Underfilling points left. “Different” needs both tails. | F2 |
| Test a mean, p-value, confidence interval | **[[43 Complete exam guide#31 Test a mean\|31]]** | Compare with the right cut-off. State the decision in words. | F2 |
| Sort scatterplots or compute correlation | **[[43 Complete exam guide#32 Correlation\|32]]** | Direction gives the sign. Tightness gives the strength. | F1 |
| Test whether correlation is significant | **[[43 Complete exam guide#32 Correlation\|32]]** | Use t with n − 2 degrees of freedom, not the z cut-offs. | F2 |
| Fit or compare lines, residuals, R² | **[[43 Complete exam guide#33 Regression\|33]]** | For a total cost, compare both lines at the same x. | F2 |

> [!warning] Limits of the recordings
> No worked method found for minimum-gate circuits or IEEE relative error (§34), or for solving a rejection question for sample size (§31). F2 has selected z values, not full z or t tables.
