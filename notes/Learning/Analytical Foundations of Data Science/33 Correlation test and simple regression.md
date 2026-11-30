---
topic: Analytical Foundations of Data Science (BUCI091H7), Statistics 4.3, testing a correlation coefficient, simple linear regression, least squares, residuals, R-squared
lecture: "lectures/BUCI091H7/Sec 4_3_default.txt"
status: notes written, not yet taught or practised
---
# Correlation test and simple regression

**The question:** students who study more tend to score higher. How many extra marks does one more hour of study buy, and how much of the variation in scores does study time explain?
**The answer:** fit the straight line $\hat y=b_0+b_1x$ that makes the squared vertical misses smallest. For the lecture's ten students the line is $\text{Score}=49.477+1.9641\times\text{Hours}$: about **2 extra marks per hour**. Its $R^2=0.3941$, so study time explains **39.41%** of the variation in scores; the other 60.59% comes from things not in the model.

> [!tip] The one idea
> **Regression draws the best straight line through a cloud of points and uses it to predict $y$ from $x$.** Correlation tells you how tightly the points hug a line; the slope tells you how steeply the line climbs; $R^2$ tells you what share of the scatter the line accounts for. Whether a correlation is real or chance is a hypothesis test, the same kind as in [[32 Hypothesis test worked example]].

Video length 30:36. Timestamps are `hh:mm:ss` in `Sec 4_3_default.txt`. Slides 50–81 were read from video frames. Previous note: [[32 Hypothesis test worked example]]. Correlation and scatter plots first appeared in week 1: [[21 Numerical summaries]].

> [!note] Not from the lecture
> Items marked "(mine)", the small worked example in Part 9 and the practice questions are mine, checked in Python. Captions have recognition errors; where audio and slides disagree I use the slides and say so.

## Part 1 — Recap: the correlation coefficient $r$ (00:00:02–00:02:17)

$r$ is between $-1$ and $+1$:

| $r$ | Picture |
|---|---|
| near $+1$ | points close to a line sloping **up** (as $x$ rises, $y$ rises) |
| near $-1$ | points close to a line sloping **down** |
| near $0$ | no *linear* pattern |

Slide 51 shows six scatter plots (e.g. $r=+.90,+.50,.00,-.90,-.50,.00$). The last $r=.00$ plot has a clear **curved** pattern: "there can be some structure which a linear correlation can't pull out" (00:01:45). Linear correlation assumes "either there is a clear linear pattern or there's nothing at all"; non-linear patterns "are outside the scope of this module" (00:02:02).

## Part 2 — The formula and the "sums of squares" shorthand (00:02:17–00:03:57)

Slide 50 defines three quantities:

$$SS_{xx}=\sum(x_i-\bar x)^2\qquad SS_{yy}=\sum(y_i-\bar y)^2\qquad SS_{xy}=\sum(x_i-\bar x)(y_i-\bar y)$$

$$r=\frac{SS_{xy}}{\sqrt{SS_{xx}}\sqrt{SS_{yy}}}$$

**Why the product $SS_{xy}$ shows the direction** (00:02:26–00:03:15): for each point, multiply "how far $x$ is from its mean" by "how far $y$ is from its mean". If both are below the mean (negative × negative) or both above, the product is **positive**. If one is above and one below, it is **negative**. Adding them up shows which way the cloud leans.

Excel: `=CORREL(array1, array2)` (slide 50).

## Part 3 — Is the correlation real? A hypothesis test (00:04:08–00:07:14)

**The problem** (00:04:08–00:04:28): with just three points "it could look like a line, but do we really believe it?" With 10,000 points and $r=0.9$ we'd be far more sure. So turn it into a hypothesis test ([[31 Hypothesis testing concepts]]).

Slide 52 ($\rho$, "rho", is the Greek letter for the *population* correlation; $r$ is the sample estimate of it):

$$H_0:\rho=0\ \ (\text{no linear correlation})\qquad H_1:\rho\ne0\ \ (\text{two-tailed})$$

**Test statistic** (slide 52):

$$t_{\text{calc}}=r\sqrt{\frac{n-2}{1-r^2}}\qquad\text{degrees of freedom}=n-2$$

The lecturer's explanation (00:05:00–00:06:10): statisticians have worked out what to measure for each type of problem and which distribution it follows if the null is true. This one follows a **Student's $t$ distribution** ("called that because the guy's name is Student") and needs a **degrees-of-freedom** number, $n-2$. "In general, for all these hypothesis tests, you'll have a test statistic and a corresponding distribution for which you can actually get these critical values for any level of significance" (00:06:32–00:06:49).

**Two ways to decide** (as in [[32 Hypothesis test worked example]]):

- **Critical value:** look up $t_{\alpha/2}$ in Appendix D with $n-2$ degrees of freedom. Reject if $|t_{\text{calc}}|>$ it.
- **p-value:** Excel `=T.DIST.2T(t, deg_freedom)`. Reject if $p<\alpha$.

## Part 4 — Example: verbal and quantitative GMAT scores (00:07:14–00:09:20)

Slides 53–56. 30 randomly chosen MBA applicants, $r=0.4356$ between verbal and quantitative scores. "Is it significant?"

| Step | Working | Result |
|---|---|---|
| 1. Hypotheses | $H_0:\rho=0$, $H_1:\rho\ne0$, $\alpha=0.05$, two-tailed | |
| 2. Decision rule | $df=n-2=30-2=28$; Appendix D gives $t_{0.025}=2.048$ | **Reject if $t_{\text{calc}}>2.048$ or $<-2.048$** |
| 3. Test statistic | $t=0.4356\sqrt{\dfrac{28}{1-0.4356^2}}=0.4356\sqrt{\dfrac{28}{0.8103}}$ | $\mathbf{2.561}$ |
| 4. Decision | $2.561>2.048$ | **reject $H_0$**: significant linear correlation |
| p-value check | `=T.DIST.2T(2.561, 28)` | $0.0161<0.05$ → reject |
| 5. Action | "admissions officers recognise that these scores tend to vary together" | |

(Step 3's arithmetic is mine; the result 2.561 is the slide's.) The lecturer's summary: this "gives an idea of whether there's a real pattern here, rather than just selling by eye" (00:09:24–00:09:40).

## Part 5 — More data lets smaller correlations count (00:09:40–00:10:26)

Slide 57 gives the smallest $|r|$ you need to call a correlation significant:

| Sample size $n$ | $r_{.05}$ | $r_{.01}$ |
|---|---|---|
| 25 | .395 | .504 |
| 50 | .279 | .361 |
| 100 | .197 | .256 |
| 200 | .139 | .182 |

"As the sample size increases, the critical value of $r$ becomes smaller. Thus, in very large samples, even very small correlations could be 'significant'." A correlation of 0.1 "looks very close to no correlation at all", so you'd need "a lot more data" to be confident it isn't noise (00:10:03–00:10:26).

> [!note] Not from the lecture
> "Significant" means distinguishable from zero. It does **not** mean large or important. In a big sample, $r=0.14$ is significant but explains only about 2% of the variation ($r^2$).

## Part 6 — Regression: the straight-line model (00:10:26–00:11:29)

**Plain words first:** *regression* fits a line so you can **predict** one variable from another.

- **Dependent (response) variable** $y$: the thing you want to predict.
- **Predictor** variable $x$: the thing you predict *with*. "It's not the thing you're predicting; it's the thing used to predict with" (00:11:21).

$$\hat y=b_0+b_1x$$

Two numbers only: $b_1$ is the **slope** (how much $y$ changes when $x$ goes up by one), $b_0$ is the **intercept** (the predicted $y$ when $x=0$). $\hat y$ ("y-hat") is the predicted value.

## Part 7 — Reading fitted lines, and their limits (00:11:29–00:15:15)

Slide 61 (each row has the lecturer's reading):

| Fitted line | Reading |
|---|---|
| $\text{Sales}=268+7.37\times\text{Ads}$ | each extra £/$1 million of advertising brings 7.37 million more sales on average; 268 is the sales with zero advertising |
| $\text{Rent}=150+1.05\times\text{SqFt}$ | each extra square foot adds **$1.05** to monthly rent |
| $\text{MPG}=49.22-0.079\times\text{Horsepower}$ | each unit of horsepower cuts mileage by 0.079 mpg |
| $\text{DrugCost}=410+550\times\text{Dependents}$ | each extra dependent adds $550 to the annual cost |

> [!note] Audio slip
> The captions say the rent rises "$1.5" and the sales rise is "$268 in terms of $68 million". The slide says **1.05** and **268**.

**The line only works inside the data's range** (00:12:07–00:13:14). Rent with 0 square feet would be $150 but "you wouldn't be renting a room which has no space". MPG with a huge horsepower would go negative, "which doesn't make any sense". The slide says the intercepts "may not be meaningful because [$x=0$] may be outside the range of observed data". Use it with caution, within a sensible domain.

**Correlation is not cause** (00:13:50–00:14:45). The model uses a relationship to *predict*; it "makes no statement about whether one variable is causing the other". Example: crime rate and unemployment rate move together, but that doesn't prove unemployment causes crime; a **confounding variable** might cause both.

**Prediction** (00:14:45–00:16:15). Sales line, spending 10 (million) on advertising:

$$\hat y=268+7.37\times10=341.7\ \text{million}$$

## Part 8 — How the line is chosen (00:16:15–00:23:15)

### The model with noise (slides 66–67, 00:16:15–00:19:30)

The *population* model has true (unknown) constants $\beta_0$ (intercept) and $\beta_1$ (slope), plus random noise $\varepsilon$:

$$y=\beta_0+\beta_1x+\varepsilon$$

Points don't lie exactly on the line. The lecturer's picture (slide 67): at each $x$, the possible $y$ values form a **normal bell curve** centred on the line ("coming out of the page"). Three assumptions about the errors:

1. They are normally distributed.
2. They have **constant variance** (the same spread everywhere).
3. They are independent of each other.

The fitted line estimates this: $\hat y$ is "the expected value of $y$ given $x$" (00:19:15). (The slide writes $\alpha$ for the error's standard deviation; it means $\sigma$.)

### Residuals (slide 71, 00:19:31–00:20:30)

A **residual** is the vertical miss for one point: observed minus predicted,

$$e_i=y_i-\hat y_i$$

Slide 71 shows 15 engines' horsepower and mpg with the fitted line $y=-0.0785x+49.216$ and a column of residuals. In Excel: draw a scatter plot, add a **trend line**.

### Least squares (slide 73, 00:21:04–00:23:15)

"If we add up all our errors, they end up to be equal to zero" (00:21:12), because positives cancel negatives. So instead **square** each miss and add:

$$SSE=\sum(y_i-\hat y_i)^2$$

The best line is the pair $b_0,b_1$ with the **smallest** SSE. You could try many pairs (or use Excel's Solver), but "through a bit of algebra and calculus there is a very specific formula" (00:22:03–00:22:17):

$$b_1=\frac{\sum(x_i-\bar x)(y_i-\bar y)}{\sum(x_i-\bar x)^2}=\frac{SS_{xy}}{SS_{xx}}\qquad\qquad b_0=\bar y-b_1\bar x$$

Notice that $b_1$ "looks similar to correlation" (00:22:17). Two consequences the lecturer notes (00:22:42–00:22:57): **the point $(\bar x,\bar y)$ is always on the line** (rearrange $b_0=\bar y-b_1\bar x$ to $\bar y=b_0+b_1\bar x$). For other models such as logistic regression "a genuine optimisation procedure which takes a bit more time" is needed.

## Part 9 — Worked by hand (mine): five points

The lecture's example (ten students) points you to the course text Section 12.4 for the data (00:23:26–00:23:35), which I don't have. Here is the same method on small numbers. *Not from the lecture; numbers checked in Python.*

Data: hours $x=1,2,3,4,5$; marks $y=2,4,5,4,5$. Means: $\bar x=3$, $\bar y=4$.

Pencil-and-paper layout, one column per step:

| $x$ | $y$ | $x-\bar x$ | $y-\bar y$ | $(x-\bar x)(y-\bar y)$ | $(x-\bar x)^2$ | $(y-\bar y)^2$ |
|---|---|---|---|---|---|---|
| 1 | 2 | −2 | −2 | 4 | 4 | 4 |
| 2 | 4 | −1 | 0 | 0 | 1 | 0 |
| 3 | 5 | 0 | 1 | 0 | 0 | 1 |
| 4 | 4 | 1 | 0 | 0 | 1 | 0 |
| 5 | 5 | 2 | 1 | 2 | 4 | 1 |
| | | | **Totals** | $SS_{xy}=6$ | $SS_{xx}=10$ | $SS_{yy}=6$ |

| Step | Working | Result |
|---|---|---|
| Slope | $b_1=SS_{xy}/SS_{xx}=6/10$ | $0.6$ |
| Intercept | $b_0=\bar y-b_1\bar x=4-0.6\times3$ | $2.2$ |
| Line | | $\hat y=2.2+0.6x$ |
| Prediction at $x=3$ | $2.2+0.6\times3$ | $4.0=\bar y$ ✓ (the line passes through the means) |

Residuals and the variation split:

| $x$ | $y$ | $\hat y$ | $y-\hat y$ | $(y-\hat y)^2$ | $(\hat y-\bar y)^2$ |
|---|---|---|---|---|---|
| 1 | 2 | 2.8 | −0.8 | 0.64 | 1.44 |
| 2 | 4 | 3.4 | 0.6 | 0.36 | 0.36 |
| 3 | 5 | 4.0 | 1.0 | 1.00 | 0.00 |
| 4 | 4 | 4.6 | −0.6 | 0.36 | 0.36 |
| 5 | 5 | 5.2 | −0.2 | 0.04 | 1.44 |
| | | **Sum** | **0** ✓ | $SSE=2.40$ | $SSR=3.60$ |

Check: $SSR+SSE=3.6+2.4=6=SST$ ✓ (next Part).

## Part 10 — How good is the fit? $R^2$ (00:24:57–end)

Slides 78–81. Take the raw spread of $y$ around its mean, $SST=\sum(y_i-\bar y)^2$ (the **total variation**; it is "not quite the variance", just no dividing by $n$, 00:25:38). It splits into two pieces:

$$\underbrace{SST}_{\text{total}}=\underbrace{SSR}_{\text{explained by the line}}+\underbrace{SSE}_{\text{unexplained (errors)}}$$

| Piece | Formula | Meaning |
|---|---|---|
| $SSR$ (regression sum of squares) | $\sum(\hat y_i-\bar y)^2$ | how far the *predictions* spread around the mean |
| $SSE$ (error sum of squares) | $\sum(y_i-\hat y_i)^2$ | how far the *actual values* miss the line |
| $SST$ | $\sum(y_i-\bar y)^2$ | total spread of $y$ |

"We won't go into proving that's the case" (00:27:23). The sums depend on how many points and what units, so divide everything by $SST$ to make them scale-free (slide 79, 00:27:31–00:28:09): $1=\frac{SSR}{SST}+\frac{SSE}{SST}$.

$$\boxed{R^2=\frac{SSR}{SST}=1-\frac{SSE}{SST}}\qquad 0\le R^2\le1$$

It is the **share of the variation in $y$ explained by the regression** (slide 80).

| $R^2$ | Because | Meaning |
|---|---|---|
| **1** | $SSE=0$ (perfect fit) | every point is on the line |
| **0** | $SSE=SST$ | knowing $x$ doesn't help predict $y$ |

> [!note] Audio slip
> The captions call SSR/SST "the coefficient of determination squared" (00:28:19). It is the coefficient of determination, written $R^2$.

**Study-time example** (slides 75–81, 00:23:15–00:30:25): ten students, hours $x$, exam score $y$:

| Quantity | Value |
|---|---|
| $SS_{xy}$ | 519.50 |
| $SS_{xx}$ | 264.50 |
| $b_1=SS_{xy}/SS_{xx}$ | $1.9641$ |
| $\bar y$, $\bar x$ | 70.1, 10.5 |
| $b_0=\bar y-b_1\bar x=70.1-1.9641\times10.5$ | $49.477$ |
| **Fitted line** | $\text{Score}=49.477+1.9641\times\text{Study}$ |
| $R^2$ | $0.3941$ |

> [!note] Audio slip
> Slide 76 prints the intercept as **49.744**, but $70.1-1.9641\times10.5=49.477$, which is also the number in the fitted equation. The 49.744 is a typo (digits swapped).

Reading it (00:23:52–00:24:33): each extra hour of study gives "a little less than 2" extra marks (the slope). A student who didn't study would be predicted about 49 (the intercept), but the data are "very close to zero", so "extrapolation is a bit tricky and you shouldn't extrapolate too far in either side". $R^2=0.3941$: 39.41% of the variation in scores is explained by study time; **60.59% is not**, from things like "reading skills, hours of sleep, hours of work at a job… or just plain random variation" (slide 81). There may be room for "a more sophisticated model" (00:30:17).

**My small example:** $R^2=SSR/SST=3.6/6=0.6$, so 60% of the variation in marks is explained.

> [!warning] Common slips
> - **Mixing up $x$ and $y$.** $x$ is the predictor (what you know); $y$ is what you predict. Swapping them gives a different line.
> - **Dividing by $SS_{yy}$ instead of $SS_{xx}$** for the slope. $b_1=SS_{xy}/SS_{xx}$.
> - **Forgetting $n-2$ degrees of freedom** in the correlation test (not $n-1$).
> - **Calling a significant correlation strong.** Significant means "not zero"; its size is $r$ (or $R^2$).
> - **Predicting far outside the data.** Rent with 0 square feet, mpg for huge horsepower.
> - **Reading a regression as cause and effect.** It only predicts.
> - **Residuals "should add to a big number".** They add to **0**; that is why we square them.
> - **Reading $R^2=0.39$ as "39% correct".** It means 39% of the *variation* is explained.

## Practice

> [!note] Not from the lecture
> New revision questions using the lecture's ideas. All answers were checked in Python.

**1. What do $r=+1$, $r=-1$ and $r=0$ say about a scatter plot?**

> [!success]- Answer
> $+1$: all points exactly on a line sloping up. $-1$: all points exactly on a line sloping down. $0$: no *linear* pattern (there could still be a curve).

**2. Write $H_0$ and $H_1$ for testing whether a correlation exists, and the test statistic.**

> [!success]- Answer
> $H_0:\rho=0$, $H_1:\rho\ne0$; $t=r\sqrt{\dfrac{n-2}{1-r^2}}$ with $n-2$ degrees of freedom.

**3. $r=0.9$ from $n=10$ points. Compute $t$ and decide at 5% two-tailed (the critical value for 8 degrees of freedom is $t_{0.025}=2.306$).**

> [!success]- Answer
> $t=0.9\sqrt{\dfrac{8}{1-0.81}}=0.9\sqrt{42.1}=5.84>2.306$, so reject $H_0$: significant correlation.

**4. $r=0.2$ from $n=30$ points. Is it significant at 5%? ($t_{0.025}=2.048$ for 28 degrees of freedom.)**

> [!success]- Answer
> $t=0.2\sqrt{\dfrac{28}{1-0.04}}=1.08<2.048$. Fail to reject: the correlation could be chance.

**5. For the data $x=1,2,3,4,5$, $y=2,4,5,4,5$, find $b_1$, $b_0$ and predict $y$ when $x=6$.**

> [!success]- Answer
> $b_1=6/10=0.6$, $b_0=4-0.6\times3=2.2$. At $x=6$: $2.2+0.6\times6=5.8$. (Only a sensible prediction if 6 is within a believable range of the data.)

**6. Using Part 9, test whether the correlation between $x$ and $y$ is significant at 5% two-tailed ($n=5$; $t_{0.025}$ for 3 degrees of freedom is 3.182).**

> [!success]- Answer
> $r=\dfrac{6}{\sqrt{10\times6}}=0.7746$. $t=0.7746\sqrt{\dfrac{3}{1-0.6}}=2.12<3.182$. Fail to reject: with only 5 points, even $r=0.77$ isn't convincing. This is why sample size matters (Part 5).

**7. Spot the slip: "The residuals of a good fit should be large and add up to a big number."**

> [!success]- Answer
> Residuals should be small, and the residuals of a least-squares line add to exactly 0 (positives cancel negatives). That is why the squares are summed instead.

**8. In the study-time example the slope is $1.9641$. In plain words, what does it say?**

> [!success]- Answer
> On average each extra hour of study goes with about 2 more exam marks (a little less than 2).

**9. $SST=6$, $SSE=2.4$. Find $SSR$ and $R^2$ and explain what $R^2$ means.**

> [!success]- Answer
> $SSR=6-2.4=3.6$. $R^2=3.6/6=0.6$ (or $1-2.4/6$). 60% of the variation in $y$ is explained by the regression; 40% is not.

**10. The rent line is $150+1.05\times\text{SqFt}$. Predict the rent for 800 square feet and say why the intercept isn't meaningful.**

> [!success]- Answer
> $150+1.05\times800=990$. The intercept (150) is the rent for 0 square feet, which doesn't exist, so it is outside the range of the data.

**11. A study finds a strong correlation between ice cream sales and drownings. Why can't we say ice cream causes drowning?**

> [!success]- Answer
> Regression and correlation only describe how the variables move together. A confounding variable such as hot weather could cause both (the lecturer's crime-and-unemployment point, 00:14:14).

**12. Explain why $b_0=\bar y-b_1\bar x$ means the line passes through $(\bar x,\bar y)$.**

> [!success]- Answer
> Put $x=\bar x$ in the line: $\hat y=b_0+b_1\bar x=(\bar y-b_1\bar x)+b_1\bar x=\bar y$. (In the Part 9 example, $x=3$ gives $\hat y=4$.)

## Next

Back to [[00 Progress]]. Earlier: [[32 Hypothesis test worked example]], [[31 Hypothesis testing concepts]], and the week-1 correlation work in [[21 Numerical summaries]].
