---
topic: Analytical Foundations of Data Science (BUCI091H7), Statistics 3.3, sampling, estimators, bias, efficiency, consistency, standard error, central limit theorem, range of sample means
lecture: "lectures/BUCI091H7/Sec 3_3_default.txt"
status: notes written, not yet taught or practised
---
# Sampling and estimation

**The question:** you can't measure everyone. If you measure 5 people and get an average, how far can that be from the true average, and what can you honestly say about it?
**The answer:** an average from a sample is itself a random number: take another sample and you get another average. The averages cluster around the true mean, with a spread called the **standard error**, $\sigma/\sqrt n$, which gets smaller as the sample gets bigger. By the **central limit theorem** those averages are close to a normal curve, so you can state a range where the sample mean should fall.

> [!tip] The one idea
> **A sample mean is a random variable with its own distribution.** The thing to learn is *that distribution*: it is centred on the true mean, and its width is $\sigma/\sqrt n$. Bigger samples give a narrower distribution.

Video length 15:31. Timestamps are `hh:mm:ss` in `Sec 3_3_default.txt`. Slides 63–84 were read from video frames. Previous note: [[29 Continuous distributions]] (the normal curve and z).

> [!note] Not from the lecture
> Items marked "(mine)" and the practice questions are mine, checked in Python. The captions have errors; where they disagree with a slide I use the slide and say so.

## Part 1 — Population and sample (00:00:01–00:01:54)

**Plain words first:** the **population** is everyone you care about. A **sample** is the few you actually measure. A number that describes the population (like its mean) is a **parameter**; the same number computed from a sample is a **statistic**.

**Slide 63, the running example.** GMAT scores of all MBA applicants: a population of $2{,}637$ people with

$$\mu=520.78\qquad \sigma=86.80$$

(the captions say "520.7" and "86.8"). "These are facts about this specific data set" (00:00:47).

**Why we sample:** "if we could [measure everyone] that'd be great. But in general, most situations you don't have that availability" (00:01:08–00:01:23). So we take a small sample and infer what the population value is, or how close we probably are.

## Part 2 — A sample mean is itself random (00:01:23–00:03:20)

Take 5 people at random and average their scores; call it $\bar x$. Take another 5: you get a different $\bar x$ (00:01:30–00:01:47). So "this sample statistic… is a **random variable**, because each time we do a trial we get a different output" (00:01:54–00:02:07).

**Slide 64, eight samples of $n=5$:**

```text
 each row = one sample of 5 people (blue dots), red ▲ = that sample's mean
                       μ = 520.78 (dashed)
  200     400     ┊     600     800
   · ·   ·  ·▲ · ·┊·  ·
     ·    ·· ▲  · ┊ ·   ·          individual scores: wide spread
   ...            ┊
   ──────────────────────────
   sample means only:   ▲ ▲▲ ▲▲ ▲   narrow spread, clustered around μ
```

Two things to see (00:02:38–00:03:12):

1. Some sample means are too high, some too low ("an overestimate… an underestimate").
2. The sample means are **much less spread out** than the individual scores, and they cluster around the true mean.

This is **statistical estimation**: investigate the *distribution of the averages* to say where the true mean probably is (00:03:12–00:03:24).

## Part 3 — Estimator, estimate, and the notation (00:03:24–00:04:50)

| Word | Plain meaning | Example |
|---|---|---|
| **Parameter** | the true value for the whole population | $\mu$, $\sigma$, $\pi$ (Greek letters) |
| **Estimator** | the *recipe* applied to a sample | "add up the sample and divide by $n$" |
| **Estimate** | the *number* the recipe gives for one sample | $\bar x=534.2$ |
| **Statistic** | a number computed from a sample | $\bar x$, $s$, $p$ (Roman letters) |

Slide 66: "We usually denote a population parameter by a lowercase Greek letter. The corresponding sample estimator is usually a Roman letter." Often a **hat** or **bar** goes on the sample version (00:03:57).

Slide 67, the three estimators:

| Estimator | Formula | Estimates |
|---|---|---|
| Sample mean | $\bar x=\dfrac1n\displaystyle\sum_{i=1}^{n}x_i$ | $\mu$ |
| Sample proportion | $p=\dfrac{x}{n}$ ($x$ = successes in the sample) | $\pi$ |
| Sample standard deviation | $s=\sqrt{\dfrac{\sum(x_i-\bar x)^2}{n-1}}$ | $\sigma$ |

The sample proportion goes with the binomial ([[28 Discrete distributions]]): number of successes divided by number of trials (00:04:28–00:04:39). The $n-1$ in $s$ was in week 1 ([[21 Numerical summaries]]).

## Part 3b — Three qualities of a good estimator (00:04:50–00:08:53)

If we knew the true mean we could compute the **sampling error** (estimate minus truth) for each sample, "sometimes negative, sometimes positive" (00:05:07–00:05:30). We don't know it, but we can still ask how the estimator behaves *over all possible samples*. Three tests:

### Bias (00:05:30–00:06:34), slide 69

$$\text{Bias}=E(\bar X)-\mu$$

Average the estimator over **all possible samples** of size $n$ and subtract the truth. If that is **0**, the estimator is **unbiased**. "Neither overstates nor understates the true parameter *on average*." The slide says $\bar x$ is an unbiased estimate of $\mu$ because $E(\bar x)=\mu$.

Marksman picture (00:06:08–00:06:34): a rifle with a misaligned sight puts every shot slightly off the bullseye. That consistent miss is a **systematic error**.

### Efficiency (00:06:34–00:07:54), slide 71

Two estimators can both be unbiased, but one has a **smaller spread** (variance). The one with less spread is **more efficient**: it lands closer to the target *on average* per attempt. The ideal is the **minimum variance unbiased estimator (MVUE)**: unbiased and as tight as possible (00:07:06).

For normal data, $\bar x$, $s$ and $s^2$ are MVUE, and so is the sample proportion for the binomial. "This doesn't exist for all types of distributions. It's just fortunate for these very popular distributions" (00:07:25–00:07:54).

```text
 More efficient           Less efficient
   ◎ tight cluster          ◎ same centre, wider scatter
```

### Consistency (00:07:54–00:08:53), slide 73

A **consistent** estimator "converges toward the parameter as the sample size increases". Compare the sampling distribution of $\bar x$ for $n=5,\ 20,\ 80$:

```text
 n=80  ─╱╲─       tall, narrow
 n=20  ─╱‾‾╲─     medium
 n=5   ─╱‾‾‾‾╲─  wide, flat
            μ   (all centred on μ, all unbiased)
```

If $n$ were almost the size of the population, the estimate would be very close to $\mu$ (00:08:36–00:08:53).

| Quality | Question it asks | Fix |
|---|---|---|
| Unbiased | is the average of all the estimates correct? | right formula (e.g. $n-1$ in $s$) |
| Efficient | how tight is the scatter? | pick the best estimator |
| Consistent | does the scatter shrink as $n$ grows? | take a bigger sample |

## Part 4 — The sampling distribution and the standard error (00:08:53–00:11:07)

The **sampling distribution** of $\bar x$ (slide 74) is the distribution of $\bar x$ over *every possible* random sample of size $n$. It has its own mean (equal to $\mu$) and its own standard deviation. That standard deviation has a special name:

$$\sigma_{\bar x}=\frac{\sigma}{\sqrt n}\qquad\text{the standard error of the mean}$$

> "The number of samples matters. It actually shrinks the overall distribution of these means." (00:09:51)

If the population is normal, $X\sim N(\mu,\sigma)$, then (slide 77)

$$\bar X\sim N\!\left(\mu,\ \frac{\sigma}{\sqrt n}\right)$$

> [!note] Audio slip
> At 00:10:27 the lecturer says "a standard deviation of mu divided by the square root of n". The slide and the formula are $\sigma/\sqrt n$.

**GMAT numbers (mine, $\sigma=86.80$):**

| Sample size $n$ | Standard error $\dfrac{86.80}{\sqrt n}$ |
|---|---|
| 5 | 38.8 |
| 20 | 19.4 |
| 30 | 15.8 |

Why a square root: **to halve the standard error you need four times the sample** ($\sqrt4=2$). Quadruple $n$ from 5 to 20 and $38.8\to19.4$ ✓.

## Part 5 — The central limit theorem (00:11:07–00:12:51)

The $\sigma/\sqrt n$ result is exact for a normal population. What if the population isn't normal, or we don't know its shape? "We can rely on one of the most fundamental laws of statistics, the **central limit theorem**" (slide 78):

> **Central limit theorem for a mean.** Draw a random sample of size $n$ from a population with mean $\mu$ and standard deviation $\sigma$. As $n$ grows, the distribution of the sample mean $\bar X$ approaches a normal distribution with mean $\mu$ and standard deviation $\sigma_{\bar x}=\sigma/\sqrt n$.

(Caveat, 00:11:21: this assumes the population has a mean and standard deviation; "not all distributions actually have that".)

**Slide 80:** start from a *uniform* population (a flat rectangle) and from a *skewed* one. Plot the distribution of the sample mean for $n=1,2,4,8$:

| $n$ | Uniform population | Skewed population |
|---|---|---|
| 1 | flat, just the population | skewed, the same |
| 2 | triangle-ish | still skewed |
| 4 | starting to look like a bell | bell-ish, a little lopsided |
| 8 | clearly bell-shaped and narrower | mostly bell-shaped and narrower |

For $n=1$ the average of one value is just the value itself, "a crude approximation of all your uniform population… not particularly useful" (00:11:58–00:12:15).

**Rule of thumb** (slide 80, 00:12:23–00:12:38): $n\ge30$ is usually enough to be confident the sample mean is nearly normal. "A much smaller $n$ can suffice for **symmetric** populations."

## Part 6 — The expected range of sample means (00:13:06–00:14:00)

Because the sample mean is (nearly) normal, standard-normal facts from [[29 Continuous distributions]] apply. About 95% of sample means fall within $\pm1.96$ standard errors of $\mu$ (slide 81):

$$\mu\;\pm\;z\,\frac{\sigma}{\sqrt n}$$

"There's a 95% chance that the true population mean is in that interval… if you want to make it 99%…" (00:13:35–00:13:47). (Careful reading, from the slide: the range is where the *sample means* should fall, centred on $\mu$.)

## Part 7 — Example: Diet Coke bottles (00:14:00–end of slide 84)

Slides 83–84. The amount in a half-litre bottle is normal with

$$\mu=505\ \text{ml},\qquad \sigma=1.2\ \text{ml}$$

> [!note] Audio slip
> The captions give the standard deviation as "0.12 millilitres" (00:14:20). The slide says **1.2 ml**, and every number below depends on that.

Companies fill above the label so that "they don't ever go below the stated amount" (00:14:08–00:14:20). **Expected 95% range of the sample mean:**

| Sample | Working | Range |
|---|---|---|
| $n=1$ (one bottle) | $505\pm1.960\times\dfrac{1.2}{\sqrt1}=505\pm2.352$ | $[502.6,\ 507.4]$ |
| $n=4$ (average of four) | $505\pm1.960\times\dfrac{1.2}{\sqrt4}=505\pm1.176$ | $[503.8,\ 506.2]$ |

Both ranges sit above 500 ml. The four-bottle range is **half as wide**, since $\sqrt4=2$.

The slide's reading (slide 84): "if we took 1,000 samples and computed the mean for each, we would expect approximately 950 of the sample means would lie within the 95% limits… But we don't really take 1,000 samples. **The importance of the CLT is that it predicts what will likely happen with that one sample.**"

> [!warning] Common slips
> - **Confusing the population's spread ($\sigma$) with the standard error ($\sigma/\sqrt n$).** $\sigma$ is for single people or bottles; $\sigma/\sqrt n$ is for *averages*.
> - **Writing $\sigma/n$** instead of $\sigma/\sqrt n$. A check: quadrupling $n$ should only halve the error.
> - **Thinking a bigger sample fixes bias.** It narrows the spread (consistency) but does nothing about a systematic error.
> - **Saying "the sample mean equals $\mu$".** It's a random number near $\mu$.
> - **Using the CLT with a tiny sample from a very skewed population.** The slide's rule is $n\ge30$.
> - **Dividing by $n$ instead of $n-1$ in $s$** (slide 67).
> - **Mixing up the three "quality" words:** unbiased = right *on average*; efficient = *tight*; consistent = *improves with $n$*.

## Practice

> [!note] Not from the lecture
> New revision questions using the lecture's ideas. All answers were checked in Python.

**1. In your own words: what is the difference between an estimator and an estimate?**

> [!success]- Answer
> The estimator is the recipe (e.g. "add and divide by $n$"). The estimate is the number that recipe gives for one particular sample.

**2. Which symbol is the parameter and which the statistic: $\mu$ or $\bar x$?**

> [!success]- Answer
> $\mu$ (Greek, the population value) is the parameter. $\bar x$ (Roman, from the sample) is the statistic.

**3. A sample of 60 patients has 18 who are uninsured. What is the sample proportion $p$?**

> [!success]- Answer
> $p=\frac{x}{n}=\frac{18}{60}=0.3$.

**4. Find $s$ for the sample $2,4,6$.**

> [!success]- Answer
> $\bar x=4$. Squared differences: $4+0+4=8$. Divide by $n-1=2$: $4$. $s=\sqrt4=2$.

**5. $\sigma=86.8$. Find the standard error of the mean for $n=5$ and for $n=20$.**

> [!success]- Answer
> $86.8/\sqrt5=38.8$ and $86.8/\sqrt{20}=19.4$. Quadrupling $n$ halved it.

**6. Spot the slip: "the standard error of the mean is $\sigma/n$."**

> [!success]- Answer
> It is $\sigma/\sqrt n$. With $\sigma/n$ the error would shrink far too fast; four times the sample size only halves it.

**7. A bottle process has $\mu=505$ ml and $\sigma=1.2$ ml. Give the expected 95% range of the mean of $n=9$ bottles.**

> [!success]- Answer
> Standard error $=1.2/\sqrt9=0.4$. $505\pm1.96\times0.4=505\pm0.784$, so $[504.2,\ 505.8]$.

**8. Estimator A is unbiased with a wide spread; estimator B is unbiased with a narrow spread. Which is more efficient?**

> [!success]- Answer
> B. Efficiency is about the variance of the estimator when both are unbiased.

**9. What does it mean to say an estimator is consistent?**

> [!success]- Answer
> As the sample size grows, its sampling distribution tightens around the true parameter value, so the estimate gets closer to it.

**10. The population is strongly skewed. Why does the lecture still use a normal curve for the sample mean when $n=40$?**

> [!success]- Answer
> The central limit theorem: for a large enough sample ($n\ge30$ is the rule of thumb on slide 80), the distribution of $\bar x$ is close to normal whatever the population's shape, with standard deviation $\sigma/\sqrt n$.

**11. Why is the bottle example's $n=4$ range narrower than the $n=1$ range, and by how much?**

> [!success]- Answer
> The standard error is $\sigma/\sqrt n$, and $\sqrt4=2$, so the half-width halves: $2.352\to1.176$ ml.

**12. A scientist says "my sample mean is 510 so the population mean is 510." Give one sentence of correction.**

> [!success]- Answer
> The sample mean is one random draw from a distribution centred on $\mu$ with spread $\sigma/\sqrt n$; it estimates $\mu$, but another sample would give a different value, so you report a range, not an exact value.

## Next

[[31 Hypothesis testing concepts]] (using the sampling distribution to make a yes/no decision). Earlier: [[29 Continuous distributions]], [[28 Discrete distributions]].
