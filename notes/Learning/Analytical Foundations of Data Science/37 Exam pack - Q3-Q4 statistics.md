---
topic: Exam pack card — Q3-Q4 statistics (print, 2 sides)
lecture: "Stats 1.1-1.3, Sec 2.1-2.4, Sec 3.1-3.3, Sec 4.1-4.3, Revision Session EVENING"
---
# Q3–Q4 — Statistics

**Method for every part** (Rev 02:03:35): name the situation, then find the formula on the sheet, then substitute with units, then answer in one sentence. **Always give a reason**: a bare choice is marked as a guess (Rev 01:44:18).

## Q3 — Data, summaries, probability, counting

| Cue | Do / write |
|---|---|
| "time series or cross-sectional?" | **Time series:** one thing over regular times ("one CEO, 2010–2017"). **Cross-sectional:** many things at one time ("2017, 500 companies") (Stats 1.1, 00:09:00) |
| "level of measurement?" | Order? no → **nominal**. Equal gaps? no → **ordinal**. True zero? no → **interval**, yes → **ratio**. E.g. stars: "ordinal: clear ranking, gaps not obviously equal" (Rev 01:45:01) |
| mean / median / mode | median = middle of the sorted values. Skewed right: mode < median < mean (Stats 1.3, 00:07:15) |
| sample SD $s$ | mean → each $x-\bar x$ → square → add → $\div(n-1)$ → $\sqrt{}$. **5, 7, 9:** $\bar x=7$; squares $4,0,4$; $8/2=4$; $s=2$ |
| population SD $\sigma$ | the same, but $\div n$. 5, 7, 9: $\sqrt{8/3}=1.633$ |
| CV | $100\,s/\bar x$ = $100\times2/7=28.6\%$. Compares spreads on different scales |
| MAD | $\sum|x-\bar x|/n=(2+0+2)/3=1.33$ (sheet only; not in the recordings I have) |
| z-score | $(x-\bar x)/s$: how many SDs from the mean. Mean 70, $s=5$, score 85 gives $z=3$ (Stats 1.3, 00:21:16) |
| quartiles, IQR | median, then $Q_1$ = median of the lower half and $Q_3$ = median of the upper half; $IQR=Q_3-Q_1$ |
| fences, outliers | inner $Q_1-1.5\,IQR$ / $Q_3+1.5\,IQR$; outer uses $3\,IQR$ (Stats 1.3, 00:28:20) |
| midrange, midhinge | $(x_{min}+x_{max})/2$; $(Q_1+Q_3)/2$ |
| box plot | labelled axis, then min, $Q_1$, median, $Q_3$, max. **Median right of centre → skewed left**; median left of centre → skewed right (Rev 01:49:23) |
| geometric mean, growth rate | $\sqrt[n]{x_1\cdots x_n}$; $GR=\left(x_n/x_1\right)^{1/(n-1)}-1$. 4504 → 6416 over 4 steps gives 9.25% a year |
| weighted / grouped mean | $\sum w_jx_j$ with the weights adding to 1; $\sum f_jm_j/n$ with $m_j$ = class midpoints |
| covariance, correlation | $s_{xy}=\sum(x-\bar x)(y-\bar y)/(n-1)$; $r=s_{xy}/(s_xs_y)$, between −1 and 1; it measures **linear** relationships only |
| "or" | $P(A\cup B)=P(A)+P(B)-P(A\cap B)$. Drop the last term only if $A$ and $B$ are mutually exclusive |
| "given" | $P(A\mid B)=P(A\cap B)/P(B)$ |
| "and" | $P(A\cap B)=P(A\mid B)P(B)$; **independent** if $P(A\cap B)=P(A)P(B)$ |
| odds | for $A$: $P(A)/(1-P(A))$. "4 to 1 against" means $P=1/(4+1)=0.2$ |
| contingency table | joint = cell/total; marginal = row or column total/total; conditional = cell/**the row or column you are given** (Sec 2.3) |
| **Bayes** (reversed "given") | (1) name the events; (2) list every given as $P(\cdot)$ or $P(\cdot\mid\cdot)$, with the direction right; (3) write what is asked; (4) $P(A\mid D)=\dfrac{P(D\mid A)P(A)}{P(D)}$. If $P(D)$ is not given, the bottom is $P(D\mid A)P(A)+P(D\mid A')P(A')$; (5) plug in and interpret. A table is also fine (Rev 01:52:10–01:56:42) |
| counting | one box per position × choices: $26^3\times10^3$, which can be left unmultiplied (Rev 01:58:00) |
| choose $r$ of $n$, order matters | $_nP_r=\frac{n!}{(n-r)!}$; $_5P_3=60$ |
| choose $r$ of $n$, order doesn't matter | $_nC_r=\frac{n!}{r!(n-r)!}$; $_5C_3=10$ |

## Q4 — Distributions, sampling, tests, regression

| Cue | Do / write |
|---|---|
| table of $x$ and $P(x)$ | check $\sum P=1$; $E(X)=\sum xP(x)$; $Var=\sum(x-\mu)^2P(x)$. Use columns $x$, $P$, $xP$, $(x-\mu)^2P$ (Sec 3.1, 00:08:04) |
| equally likely whole numbers $a..b$ | discrete uniform: $P=\frac{1}{b-a+1}$; mean $\frac{a+b}{2}$; die: 3.5 |
| any value from $a$ to $b$ | continuous uniform: $P(X\le x)=\frac{x-a}{b-a}$. $U(15,30)$: $P(X\le20)=\frac{5}{15}=0.333$; mean 22.5; SD $\sqrt{(b-a)^2/12}=4.33$ |
| $n$ trials, success/fail, same $\pi$, independent | **binomial**: say why, then $n=\dots$, $\pi=\dots$. Mean $n\pi$; SD $\sqrt{n\pi(1-\pi)}$, worked out to a decimal (Rev 02:00:16) |
| "exactly $x$" | $P(X=x)=\frac{n!}{x!(n-x)!}\pi^x(1-\pi)^{n-x}$. $n=4$, $\pi=.2$: $P(X=2)=6(.04)(.64)=0.1536$ |
| "at most 1" / "at least 2" | add the terms: $P(0)+P(1)=0.8192$; at least 2 $=1-P(X\le1)=0.1808$ (Sec 3.1, 00:27:06) |
| normal: standardise | $z=(x-\mu)/\sigma$; back the other way: $x=\mu+z\sigma$ |
| standard error | $\sigma_{\bar x}=\sigma/\sqrt n$: the spread of **averages**. $1.25/\sqrt{16}=0.3125$ |
| "within what interval… with 90%" | $\mu\pm z\,\sigma/\sqrt n$, with $z$ from the sheet's **Middle Area** column: .90 → 1.645, .95 → 1.96, .99 → 2.576. "90% of sample means of size $n$ fall in here" |
| confidence interval for $\mu$ | the same, centred on $\bar x$: $\bar x\pm z\,\sigma/\sqrt n$ (Sec 4.2, 00:10:29) |
| Type I / II, power | $\alpha=P(\text{reject }H_0\mid H_0\text{ true})$; $\beta=P(\text{fail to reject}\mid H_0\text{ false})$; power $=1-\beta$. Over 1000 tests: $\alpha\times1000$. Write the definition (Rev 02:09:06) |
| **z-test for a mean** ($\sigma$ known) | (1) $H_0$/$H_1$: is it "greater than", "less than" or "different"? (2) $\alpha$ → critical $z$ from the sheet's table; (3) $z_{calc}=\frac{\bar x-\mu_0}{\sigma/\sqrt n}$; (4) reject if it is past the critical value; (5) say what it means in context |
| z-test example | $\mu_0=216$, $\sigma=.023$, $n=50$, $\bar x=216.007$: $SE=0.003253$, $z=2.152$. Right-tailed .05: $2.152>1.645$, reject. Two-tailed: $>1.96$, reject (Sec 4.2) |
| p-value | the tail area beyond $z_{calc}$ (doubled for two tails). Reject if $p<\alpha$ |
| is the correlation real? | $H_0:\rho=0$. $t=r\sqrt{\frac{n-2}{1-r^2}}$, d.f. $n-2$, compared with the $t$ critical value given in the question (Sec 4.3, 00:04:08) |
| fit the line | $b_1=SS_{xy}/SS_{xx}$, $b_0=\bar y-b_1\bar x$ |
| fit example | $x=1,2,3$; $y=2,3,7$: $\bar x=2$, $\bar y=4$, $SS_{xy}=5$, $SS_{xx}=2$, so $b_1=2.5$, $b_0=-1$ |
| $R^2$ | $1-SSE/SST$: the share of variation in $y$ explained. Example: $SSE=1.5$, $SST=14$, so $R^2=0.893$ ($=r^2$; $r=0.945$, $t=2.89$) |
| interpret the slope | "For every increase of **1 [x-unit]** in [x], [y] increases by **$b_1$ [y-units]**" (decreases if $b_1<0$) (Rev 02:11:27) |
| predict | substitute $x$, show the line, give the units: $15.73+0.032(3000)=111.73$ W |
| is the intercept meaningful? | "At $x=0$, $\hat y=b_0$." Then judge with a reason: is $x=0$ realistic, and is it inside the data? A negative value that can't happen is nonsense (Rev 02:13:37) |
| correlation vs cause | regression predicts; it says nothing about causation. A confounding variable may drive both (Sec 4.3, 00:13:50) |

**Formula sheet p.2 (z):** middle area .50/.80/.90/.95/.98/.99 → $z$ = 0.675/1.282/1.645/1.960/2.326/2.576.

**Critical values:** $\alpha=.10$: one-tailed 1.282, two-tailed 1.645. $\alpha=.05$: 1.645 and 1.960. $\alpha=.01$: 2.326 and 2.576.
