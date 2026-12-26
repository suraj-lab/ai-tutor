---
topic: Exam pack — sample paper fully worked, in exam layout (print, 2-3 sides)
lecture: "AFoDSSampleExam.pdf; Revision Session EVENING (Felix's and David's model answers)"
---
# Sample paper — model answers in exam layout

> [!warning] Don't open this until you've sat the sample paper with cards 35–37 and the formula sheet.

**1(a)** DNF = an OR of clauses, each clause an AND of literals; $\neg$ only on variables; no nesting.
1. DNF. 2. Not DNF: it uses the XOR connective. 3. DNF: a single clause. 4. Not DNF: a negated clause $\neg(A\wedge B)$. 5. DNF.

**1(b)** $\psi=\underbrace{(X\wedge Y)}_{\alpha}\wedge\underbrace{(X\oplus Z)}_{\beta}\wedge\underbrace{(Z\to Y)}_{\gamma}$

| X | Y | Z | α | β | γ | ψ |
|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| 0 | 0 | 1 | 0 | 1 | 0 | 0 |
| 0 | 1 | 0 | 0 | 0 | 1 | 0 |
| 0 | 1 | 1 | 0 | 1 | 1 | 0 |
| 1 | 0 | 0 | 0 | 1 | 1 | 0 |
| 1 | 0 | 1 | 0 | 0 | 0 | 0 |
| 1 | 1 | 0 | 1 | 1 | 1 | **1** |
| 1 | 1 | 1 | 1 | 0 | 1 | 0 |

The only satisfying assignment is $X=1, Y=1, Z=0$.

**1(c)** The most significant bit is 1, therefore the number is negative. Flip the bits and add one: `0…010` + 1 = `0…011` $=2^1+2^0=3$. The number is **−3**.

**1(d)** Positive, so the sign bit is 0.
- $1/7\times2=2/7$ (0), $2/7\times2=4/7$ (0), $4/7\times2=8/7$ (1, keep $1/7$): repeats. So $1/7=0.001001001\ldots_2$.
- Scientific notation: $1.001001\ldots\times2^{-3}$.
- Exponent $-3+127=124$ (single-precision bias 127, Lecture 5 Part 3). $124=64+32+16+8+4$ = `01111100`.
- Fraction: the 23 bits after the leading 1 are `00100100100100100100100`; the next bit is 1 (then `001…`), so round up.
- **`0 | 01111100 | 00100100100100100100101`**

*(David's model answer stores 125 = `01111101`, from a bias of 128.)*

**2(a)** i. $-2\big(0(-1)+(-3)(3)+1(-3)\big)=-2(-12)=24$.
ii. Row 1: $3(-3)+3(-1)+(-3)(3)=-21$. Row 2: $-2(-3)+2(-1)+(-3)(3)=-5$. Then $(-21,-5)+(1,0)=(-20,-5)$.
iii.
```
              [ 1 -2]   [-4  3]
              [-4 -1]   [-4  1]
   [-1  0]    [-1  2]   [-4  -1]
   [-3 -3]    [ 9  9]   [-72 36]
```
iv. $\begin{pmatrix}2&2\\1&-4\end{pmatrix}\begin{pmatrix}-3&-1\\0&1\end{pmatrix}=\begin{pmatrix}-6&0\\-3&-5\end{pmatrix}$, then $\times\begin{pmatrix}1&3\\-1&-2\end{pmatrix}=\begin{pmatrix}-6&-18\\2&1\end{pmatrix}$.

**2(b)** $D=\begin{pmatrix}-3&0&0\\0&3&0\\0&0&1\end{pmatrix}$. $D$ is a diagonal $3\times3$ matrix (the same size as $A$) with the eigenvalues of $A$ on its diagonal and zeros elsewhere. Their order matches the eigenvectors in the columns of $P$.

**2(c)** i. The paragraph and picture from card 36.

ii. $\mathbf u_1=\frac{1}{\sqrt2}(0,1,-1)$, $\mathbf v_1^T=\frac{1}{\sqrt2}(-1,1)$, $\sigma_1=1$. $\mathbf u_2=\frac{1}{\sqrt6}(-2,1,1)$, $\mathbf v_2^T=\frac{1}{\sqrt2}(1,1)$, $\sigma_2=\sqrt3$. The third column of $U$ has no $\sigma$, so it drops out.
$$M=1\cdot\tfrac12\begin{pmatrix}0&0\\-1&1\\1&-1\end{pmatrix}+\tfrac{\sqrt3}{\sqrt6\sqrt2}\begin{pmatrix}-2&-2\\1&1\\1&1\end{pmatrix}=\tfrac12\begin{pmatrix}-2&-2\\0&2\\2&0\end{pmatrix}=\begin{pmatrix}-1&-1\\0&1\\1&0\end{pmatrix}$$
using $\frac{\sqrt3}{\sqrt6\sqrt2}=\frac{\sqrt3}{\sqrt2\sqrt3\sqrt2}=\frac12$.

iii. With $\sigma_2=0$: $M_1=\sigma_1\mathbf u_1\mathbf v_1^T=\begin{pmatrix}0&0\\-\frac12&\frac12\\\frac12&-\frac12\end{pmatrix}$, and $M-M_1=\begin{pmatrix}-1&-1\\\frac12&\frac12\\\frac12&\frac12\end{pmatrix}$. The largest absolute value is **1**. Why it is interesting: the "why" paragraph from card 36.

**3(a)** 1. Cross-sectional: the same time point (2017), different companies. 2. Time series: one person (one CEO) over a number of years.

**3(b)** Ordinal: there is a clear ranking, so it is not just categorical. It is not interval, because the gaps between the star levels are not obviously equal.

**3(c)**
```text
Score
     |------------[----------------|-------]-----------|
     42           61               77      85          96
```
Skewed to the left, because the median is to the right of the centre ($Q_2-Q_1=16>Q_3-Q_2=8$).

**3(d)** Events: $A$ = made on machine A, $D$ = defective. Given: $P(A)=0.5$, $P(B)=0.5$, $P(D)=4/100$, $P(D\mid A)=6/100$. Want $P(A\mid D)$, the reverse direction, so use Bayes:
$$P(A\mid D)=\frac{P(D\mid A)P(A)}{P(D)}=\frac{(6/100)(0.5)}{4/100}=\frac{3}{100}\times\frac{100}{4}=\frac34$$
So 75% of defective parts come from machine A. That is more than half, which makes sense, since A's defect rate (6%) is above the overall rate (4%).

**3(e)** $26\times26\times26\times10\times10\times10=26^3\times10^3=17{,}576{,}000$.

**4(a)** This is a binomial problem: 10 independent customers, each pays by Amex or not, with the same $\pi=20/100=0.2$; $n=10$.
Expected number $=n\pi=10\times0.2=2$. SD $=\sqrt{n\pi(1-\pi)}=\sqrt{10(0.2)(0.8)}=\sqrt{1.6}\approx1.265$.

**4(b)** i. $\sigma_{\bar x}=\sigma/\sqrt n=1.25/\sqrt{16}=1.25/4=0.3125$ mpg.
ii. Middle area 0.90 gives $z=1.645$ (formula sheet). $27.0\pm1.645\times0.3125=27.0\pm0.514$, so **[26.49, 27.51] mpg**. 90% of the time, the mean of 16 fill-ups falls in this range.

**4(c)** $\alpha=P(\text{reject }H_0\mid H_0\text{ true})$ is the probability of a Type I error. Expected number $=0.05\times1000=50$.

**4(d)** i. For every increase of 1 MHz in microprocessor speed, the power dissipation increases by 0.032 watts.
ii. $15.73+0.032\times3000=15.73+96=111.73$ watts.
iii. The intercept is the power dissipation at 0 MHz: 15.73 W. It is not meaningful, because a processor speed of zero is a broken machine, and zero is outside the range of the data.
