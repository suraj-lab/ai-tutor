---
topic: Lecture index, every lecture in one line per idea (bring with the formula sheet and page 40)
lecture: "all BUCI091H7 lectures, via notes 01-33; lines drafted by a helper model from the notes and checked by the lead"
---

> [!warning] Superseded by [[42 Exam sheet (bring this)]]. Don't print this one.
# Lecture index: breadth, one line per idea

Use it for anything the exam page doesn't cover. Lecture order; (lecture, timestamp). Formulas already on the formula sheet are left out.

## Vectors and matrices (LA 1.1–1.3)
- **Dot product** (1.1, 00:17:06): $x_1y_1+\dots+x_dy_d$ for same-dimension vectors; the result is one number, not a vector.
- **Dot product sign** (1.2, 00:17:23): $\mathbf{x}\cdot\mathbf{y}>0$ means angle below $90^\circ$; $=0$ means orthogonal; $<0$ means angle above $90^\circ$.
- **Angle between vectors** (1.2, 00:17:23): $\theta=\arccos\frac{\mathbf{x}\cdot\mathbf{y}}{\lVert\mathbf{x}\rVert\,\lVert\mathbf{y}\rVert}$.
- **Length** (1.2, 00:10:31): $\lVert\mathbf{x}\rVert=\sqrt{\mathbf{x}\cdot\mathbf{x}}$, the square root of the sum of squared entries; only the zero vector has length 0.
- **Unit vector** (1.2, 00:10:31): $\frac{1}{\lVert\mathbf{x}\rVert}\mathbf{x}$ has length 1 and the same direction as $\mathbf{x}$; impossible for $\mathbf{0}$, whose length is 0.
- **Subtraction direction** (1.2, 00:06:48): $\mathbf{a}-\mathbf{b}$ is the arrow from the tip of $\mathbf{b}$ to the tip of $\mathbf{a}$, since $\mathbf{b}+(\mathbf{a}-\mathbf{b})=\mathbf{a}$.
- **Hyperplane split** (1.2, 00:24:27): $\mathbf{u}\cdot\mathbf{v}>0$, $=0$, $<0$: $\mathbf{v}$ is above, on, or below the hyperplane through the origin at $90^\circ$ to $\mathbf{u}$.
- **Matrix times vector** (1.3, 00:12:18): $A\mathbf{x}=x_1\mathbf{c}_1+\dots+x_n\mathbf{c}_n$, where $\mathbf{c}_j$ is column $j$; $A$ needs $n$ columns for $\mathbf{x}$ of dimension $n$; the result has $m$ entries.
- **Columns of A** (1.3, 00:22:31): the columns are $A\mathbf{e}_x$ and $A\mathbf{e}_y$ (in $\mathbb{R}^2$), the images of the unit vectors; knowing them fixes where every point goes.
- **Linear transformation** (1.3, 00:22:31): matrix-vector maps send lines to lines and $\mathbf{0}$ to $\mathbf{0}$; that is why they're called linear transformations.

## Systems, Gauss–Jordan, eigenvectors, inverses (LA 2.1–2.3, 3.1)
- **Consistent or not** (2.1, 00:07:41): No solution means inconsistent; one or infinitely many means consistent. Never exactly two.
- **Reduced row echelon form** (2.2, 00:08:40): Row echelon form plus every pivot is $1$, and each pivot column is zero everywhere else.
- **Zero row in the answer** (2.2, 00:17:42): A zero row with non-zero right-hand side means no solution; with right-hand side $0$ it's harmless.
- **Free variables** (2.2, 00:17:42): Variables in pivot columns are dependent; the others are free, moved to the right-hand side and renamed as parameters.
- **Matrix product order** (3.1, 00:15:35): $AB\neq BA$ in general, even for square matrices; $BA$ may not even be defined.
- **Inverse** (3.1, 00:17:39): Only square matrices have an inverse, with $AA^{-1}=A^{-1}A=I$; some square matrices have none.
- **Solving $AB=C$** (3.1, 00:17:39): If $A$ is invertible, $AB=C$ gives $B=A^{-1}C$: multiply from the left, so $A^{-1}$ goes in front of $C$.
- **2×2 inverse** (3.1, 00:25:45): $\begin{pmatrix}a&b\\c&d\end{pmatrix}$ has an inverse iff $ad-cb\neq0$; swap $a$ and $d$, negate $b$ and $c$, divide by $ad-cb$.
- **Zero vector** (2.3, 00:04:25): $\mathbf 0$ is never an eigenvector, though $A\mathbf 0=\lambda\mathbf 0$ always holds; any non-zero multiple of an eigenvector keeps its eigenvalue.
- **Negative eigenvalue** (2.3, 00:09:32): For $\lambda=-2$, $A-\lambda I$ adds $2$ to each diagonal entry, since $-\lambda=+2$.
- **Triangular eigenvalues** (2.3, 00:17:12): For a triangular or diagonal matrix, the eigenvalues are simply the diagonal entries.
- **Eigenvalue 1** (2.3, 00:21:46): Eigenvalue $1$ gives a steady state, $A\mathbf x=\mathbf x$; with no eigenvalue $1$ the population dies out or grows (cycles aside).

- **Three cases from the reduced form** (2.2, 00:17:42): only diagonal 1s → unique solution; zero row with non-zero right side → none; zero rows with 0 right side and leftover variables → infinitely many.
## Eigendecomposition and SVD (LA 3.2–3.3)
- **Diagonalizable matrix** (3.2, 00:07:32): $A$ is diagonalizable if $A=PDP^{-1}$ with $P$ invertible and $D$ diagonal.
- **Not every square matrix** (3.2, 00:07:32): Not every $n\times n$ matrix is diagonalizable; the lecture skips the test for it.
- **Coefficients by dot product** (3.2, 00:00:55): Dot products give the coefficients only for orthogonal unit $\mathbf v_i$ with $\mathbf u$ a combination of them; otherwise solve linear equations.
- **Matrix powers** (3.2, 00:18:00): If $M=PDP^{-1}$ then $M^k=PD^kP^{-1}$; $D^k$ raises each diagonal entry to the power $k$.
- **Compression limit** (3.2, 00:21:12): Compression zeroes the smallest $|\lambda|$; it works only for square, diagonalizable matrices, which is why we need the SVD.
- **Singular pair** (3.3, 00:00:39): Singular pair: $A\mathbf v=\sigma\mathbf u$ and $A^T\mathbf u=\sigma\mathbf v$; $\mathbf u$ is left ($m$ entries), $\mathbf v$ is right ($n$ entries).
- **Singular values from $A^TA$** (3.3, 00:04:13): Singular values $\sigma_i$ are the square roots of the eigenvalues of $A^TA$, which is $n\times n$ and symmetric.
- **SVD shapes** (3.3, 00:08:47): $A=U\Sigma V^T$ for $m\times n$ $A$: $U$ is $m\times m$, $V$ is $n\times n$, both orthogonal; $\Sigma$ is $m\times n$.
- **SVD as a sum** (3.3, 00:14:56): SVD is a sum $\sum_i \sigma_i\mathbf u_i\mathbf v_i^T$; big $\sigma_i$ matter most, so keep the first few terms for an approximation.
- **Computing the SVD** (3.3, 00:19:36): Eigenvectors $\mathbf v_i$ of $A^TA$ give $V$ and $\sigma_i=\sqrt{\lambda_i}$; then $\mathbf u_i=A\mathbf v_i/\sigma_i$.

- **Spectral decomposition** (3.2, 00:11:46): every real **symmetric** matrix is orthogonally diagonalizable, $A=PDP^T$ with $P^{-1}=P^T$.
- **PCA** (3.3, 00:25:07): put samples in the rows of $A$; the rows of $V^T$ are the directions of most variance in the data.
## Logic and Boolean algebra (4.1–4.2)
- **Proposition** (4.1, 00:00:00): a statement that is only true or false; imperatives, questions and self-referential sentences are not propositions.
- **Inclusive OR** (4.1, 00:06:14): $X\lor Y$ is also true when both are true; only $\oplus$ excludes the both-true case.
- **Why a false premise makes $X\to Y$ true** (4.1, 00:06:14): a promise only applies when $X$ happens, so with $X$ false nothing was promised and nothing can be broken.
- **Three connectives suffice** (4.1, 00:19:05): anything written with $\to$ or $\oplus$ can be written with $\{\wedge,\lor,\neg\}$ alone; $\to$ is shorthand.
- **XOR rewrite** (4.1, 00:25:17): $X\oplus Y\equiv(X\wedge\neg Y)\lor(\neg X\wedge Y)$; it is true exactly when the two values differ.
- **Distributive law** (4.2, 00:02:42): $\wedge$ and $\lor$ each distribute over the other, in both directions; arithmetic only lets $\cdot$ distribute over $+$.
- **Absorption** (4.2, 00:02:42): $A\lor(A\land B)=A$ and $A\land(A\lor B)=A$; $B$ can never change the outcome.
- **De Morgan** (4.2, 00:14:29): $\neg(A\lor B)=\neg A\land\neg B$ and $\neg(A\land B)=\neg A\lor\neg B$; push the negation in and flip the operator.
- **Algebraic route to DNF** (4.2, 00:29:55): apply double negation, De Morgan (always inward) and $\wedge$-over-$\lor$ distribution until no rule applies.
- **Consistent system** (4.2, 00:19:34): several propositions that must hold together; join them with $\wedge$ and they are consistent if one assignment satisfies the joined formula.

## Number representation (Lecture 5)
- **Negative exponent** (L5 P1, 00:02:26): $b^{-k}=1/b^k$, so $2^{-3}=1/8$, not $-8$; a negative exponent never makes the result negative.
- **Unsigned range** (L5 P1, 00:12:00): $n$ bits give $2^n$ patterns representing $0$ to $2^n-1$, so the largest value is one less than the pattern count.
- **Integer to binary** (L5 P1, 00:12:00): divide by two repeatedly; read the remainders bottom to top, so the first remainder is the units bit.
- **Sign-magnitude flaw** (L5 P2, 00:00:16): it has two zeros ($0000$ and $1000$), and ordinary bitwise addition does not give correct signed sums.
- **Two's complement range** (L5 P2, 00:05:55): $-2^{n-1}\leq x\leq2^{n-1}-1$; the range is asymmetric, so 4 bits hold $-8$ but not $+8$.
- **Subtract in two's complement** (L5 P2, 00:05:55): to compute $x-y$, negate $y$ in the same width, add, and discard the carry beyond the width.
- **Signed overflow test** (L5 P2, 00:10:54): for same-format operands, overflow occurs only when two positives give a negative sum or two negatives give a nonnegative sum.
- **Carry is not overflow** (L5 P2, 00:10:54): a carry out of the top bit does not by itself mean signed overflow; $2+(-2)$ carries out yet is correct.
- **Why exponent bias 127** (L5 P3, 00:02:45): $E=e+127$ is stored as a nonnegative field so it holds both signs; it is not two's complement.
- **Zero and subnormals** (L5 P3, 00:07:49): $E=0$, $F=0$ is signed zero; $E=0$, $F
eq0$ is subnormal, with **no implicit leading 1**.
- **Infinity and NaN** (L5 P3, 00:07:49): $E=255$ with $F=0$ is signed infinity; with $F\neq0$ it is NaN, "not a number".
- **Catastrophic cancellation** (L5 P3, 00:14:06): subtracting nearly equal approximations leaves a small difference, so earlier rounding errors can dominate it.

- **Ones' complement** (L5 P2, 00:04:02): negate by inverting every bit; $+0=0000$ and $-0=1111$, so the two-zero problem remains.
## Data, graphs, summaries (Stats 1.1–1.3)
- **Descriptive vs inferential** (Stats 1.1, 00:00:29): Descriptive statements are true of the data you hold; inferential ones leap from that data to a larger population.
- **Time series vs cross-sectional** (Stats 1.1, 00:09:00): A time series measures one quantity at regular intervals; cross-sectional is everything at one point in time.
- **Likert scales** (Stats 1.1, 00:19:35): Treated as interval by assumption: equal gaps between neighbouring agree-options, "whether it's true or not".
- **Histogram bins** (Stats 1.2, 00:06:45): Bins include their lower limit and exclude the upper, $a \le x < b$; they must not overlap and must have equal width.
- **Sturges' rule** (Stats 1.2, 00:06:45): Each doubling of sample size adds one histogram bin; it is a suggestion, not a requirement.
- **Skew is named by the tail** (Stats 1.2, 00:14:51): Named by the long tail, not the bulk: skewed right means the tail points right, even with data bunched left.
- **Log axis** (Stats 1.2, 00:20:10): Each tick multiplies rather than adds; multiplicative (compounding) growth plots as a straight line.
- **Non-zero origin** (Stats 1.2, 00:27:03): Bars must start at zero; if they don't, you can't multiply or divide the bar values, so ratios mislead.
- **Scatter plot and cause** (Stats 1.2, 00:24:15): A scatter pattern is not cause: a third variable may drive both, so you cannot make a causal link from it.
- **Modes** (Stats 1.3, 00:05:06): A dataset can have several modes (bimodal) or none if every value is unique.
- **Skew and the mean** (Stats 1.3, 00:07:15): Skewed right, the mean is pulled furthest into the tail; it moves faster than the median when large values appear.
- **Squaring deviations** (Stats 1.3, 00:13:55): Squaring keeps every deviation positive so they cannot cancel; the standard deviation is the root, back in the data's units.
- **Chebyshev** (Stats 1.3, 00:18:30): For any data, at least $1-1/k^2$ of values lie within $k$ standard deviations of the mean; Gaussian data gives 68, 95, 99.7%.
- **Outlier rule** (Stats 1.3, 00:22:05): More than 2 standard deviations from the mean is "unusual"; more than 3 is an "outlier"; both are prompts to investigate further, not automatic deletions.
- **Quartiles** (Stats 1.3, 00:25:00): $Q_1$ is the median of the lower half and $Q_3$ the median of the upper half; IQR $= Q_3 - Q_1$ spans the middle 50%.
- **Box-plot fences** (Stats 1.3, 00:28:20): Inner fences lie $1.5\,$IQR beyond $Q_1$ and $Q_3$: past them is an outlier; outer fences at 3 IQR mark extreme outliers.
- **Skewness sign** (Stats 1.3, 00:37:40): Skewness below 0 means a left tail, above 0 a right tail; cubing keeps each deviation's sign.
- **Correlation is linear only** (Stats 1.3, 00:32:00): $r$ measures only straight-line association; $r$ near 0 means no linear relationship, which can still hide a real curved one.

- **Midrange vs trimmed mean** (Stats 1.3, 00:10:20): midrange is very sensitive to one extreme value; the trimmed mean drops a share of the smallest and largest values, then averages the rest.
## Probability (Stats Sec 2.1–2.4)
- **Probability range** (Stats 2.1, 00:05:06): $0 \le P(A) \le 1$; 0 means the event cannot occur, 1 means it is absolutely certain.
- **Empirical probability** (Stats 2.1, 00:08:06): repeat the experiment and count: $P(A) = f/n$, the times $A$ occurred over the total trials, gives an estimate.
- **Law of large numbers** (Stats 2.1, 00:10:38): as trials grow, the observed proportion approaches the true probability; a few trials can be mostly luck.
- **Complement** (Stats 2.2, 00:00:41): $A'$ is everything in $S$ except $A$, so $P(A') = 1 - P(A)$.
- **Mutually exclusive** (Stats 2.2, 00:05:36): $A \cap B = \phi$, so both cannot occur; only then is the overlap zero, so $P(A \cup B) = P(A) + P(B)$.
- **Binary events** (Stats 2.2, 00:06:47): mutually exclusive and collectively exhaustive, so an event and its complement form a binary pair.
- **Conditional condition** (Stats 2.2, 00:07:59): $P(A \mid B) = P(A \cap B)/P(B)$ applies only when $P(B) > 0$; $B$ becomes the new whole.
- **Odds to probability** (Stats 2.2, 00:15:29): odds of $b$ to $a$ against $A$ mean $P(A) = a/(a+b)$, since odds are quoted against winning.
- **Independence** (Stats 2.2, 00:17:14): $A$ and $B$ are independent when $P(A \mid B) = P(A)$, meaning knowing $B$ changes nothing about $A$.
- **Tree diagram** (Stats 2.3, 00:07:23): first branches are marginal probabilities, second branches are conditional; multiply along a path for a joint probability.
- **Prior and posterior** (Stats 2.4, 00:00:03): Bayes' theorem revises a prior $P(B)$ after event $A$ occurs to give a posterior $P(B \mid A)$.
- **Base-rate trap** (Stats 2.4, 00:06:26): when the condition is rare, false positives from the large healthy group can outnumber true positives; always take the base rate into account.
- **Counting rule** (Stats 2.4, 00:14:37): if event $A$ can occur in $n_1$ ways and $B$ in $n_2$ ways, together they occur in $n_1 \times n_2$ ways.
- **Permutation or combination** (Stats 2.4, 00:18:46): order matters gives a permutation; order doesn't matter gives a combination, which divides by $r!$ since each group is counted $r!$ times.

## Distributions and sampling (Stats Sec 3.1–3.3)
- **Binomial conditions** (Stats 3.1, 00:24:30): fixed $n$, two outcomes per trial, same $\pi$ every trial, and independent trials.
- **At least / more than** (Stats 3.1, 00:27:06): $P(X\ge k)=1-P(X\le k-1)$ and $P(X>k)=1-P(X\le k)$; the CDF at $k$ already includes $k$.
- **Binomial shape** (Stats 3.1, 00:19:44): $\pi<0.5$ skews right, $\pi>0.5$ skews left, and $\pi=0.5$ is symmetric.
- **Binomial factor** (Stats 3.1, 00:19:44): $\pi^x(1-\pi)^{n-x}$ is the chance of one particular sequence; $\frac{n!}{x!(n-x)!}$ counts the orders.
- **Continuous points** (Stats 3.2, 00:00:03): $P(X=c)=0$ for any single value, so ask for intervals; $P(a\le X\le b)=P(a<X<b)$.
- **Density is not a probability** (Stats 3.2, 00:01:46): $f(x)$ can exceed 1; probabilities are areas under the curve, and the total area must be 1.
- **Normal rule of thumb** (Stats 3.2, 00:15:37): about 68% of the area lies within $\mu\pm1\sigma$ and about 99.7% within $\mu\pm3\sigma$.
- **Area 0 to $z$ only** (Stats 3.2, 00:15:37): Table C-1 gives the area from 0 to $z$ only; for $P(Z<z)$ with $z>0$, add the left half, 0.5000.
- **Percentile to score** (Stats 3.2, 00:21:37): use $x=\mu+z\sigma$: multiply by $\sigma$, then add $\mu$.
- **Estimator vs estimate** (Stats 3.3, 00:03:24): the estimator is the recipe applied to a sample; the estimate is the number it gives for one sample.
- **Three qualities** (Stats 3.3, 00:04:50): unbiased means $E(\bar X)=\mu$; efficient means smaller variance among unbiased estimators; consistent means the spread shrinks as $n$ grows.
- **Bigger n does not cure bias** (Stats 3.3, 00:04:50): a larger sample narrows the spread but does nothing about a systematic error (a consistent miss).
- **Standard error halving** (Stats 3.3, 00:08:53): $\sigma/\sqrt n$; to halve it you need four times the sample, since $\sqrt4=2$.
- **Central limit theorem** (Stats 3.3, 00:11:07): for $n\ge30$ the sample mean is nearly normal whatever the population shape; symmetric populations may need less.

## Tests, correlation, regression (Stats Sec 4.1–4.3)
- **Null and alternative** (Sec 4.1, 00:02:18): $H_0$ and $H_1$ must be mutually exclusive (no overlap) and collectively exhaustive (cover every possibility).
- **Fix the rules first** (Sec 4.1, 00:05:29): Set $H_0$, $\alpha$ and the decision rule before collecting data; choosing them after looking is open to abuse.
- **Fail to reject** (Sec 4.1, 00:08:24): Consistent data never prove $H_0$; the two decisions are reject $H_0$ or fail to reject $H_0$.
- **$\alpha$ and $\beta$ trade-off** (Sec 4.1, 00:12:21): For fixed $n$, smaller $\alpha$ raises $\beta$; more data improves both. You choose $\alpha$; $\beta$ follows from the distributions.
- **Where $\mu_0$ comes from** (Sec 4.1, 00:13:51): The benchmark $\mu_0$ is set from past experience, a standard, a target or a product specification, never computed from the sample.
- **Two-tailed split** (Sec 4.1, 00:17:20): In a two-tailed test $\alpha$ is split between the tails, $\alpha/2$ in each.
- **$z$ as a distance** (Sec 4.2, 00:01:33): $z_{\text{calc}}$ counts standard errors between the sample mean and $\mu_0$; if $H_0$ is true, it should sit near zero.
- **Right to two-tailed** (Sec 4.2, 00:06:19): Switching from right-tailed to two-tailed leaves $z_{\text{calc}}$ unchanged; only the critical value moves outward.
- **p-value** (Sec 4.2, 00:07:53): The p-value is the probability of a result at least as extreme as yours if $H_0$ were true; reject when $p<\alpha$.
- **CI shortcut** (Sec 4.2, 00:10:29): A two-tailed test at 5% rejects $H_0:\mu=\mu_0$ when the 95% confidence interval for $\mu$ does not contain $\mu_0$.
- **Sign of $r$** (Sec 4.3, 00:02:17): $(x_i-\bar x)(y_i-\bar y)$ is positive when both are above or both below their means, so the sum shows the lean.
- **Critical $|r|$ shrinks with $n$** (Sec 4.3, 00:09:40): Critical $|r|$ at 5% shrinks with $n$: 0.395 at $n=25$, 0.139 at $n=200$.
- **Residuals** (Sec 4.3, 00:16:15): Residuals sum to zero (positives cancel), so least squares minimises the sum of squared residuals.
- **Splitting the variation** (Sec 4.3, 00:24:57): Total spread of $y$ splits exactly: $SST=SSR+SSE$ (explained by the line plus unexplained errors).
