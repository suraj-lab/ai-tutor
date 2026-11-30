---
topic: Analytical Foundations of Data Science (BUCI091H7), Statistics 4.2, worked z-test for a mean with known sigma, right-tailed and two-tailed, p-value approach, confidence-interval approach
lecture: "lectures/BUCI091H7/Sec 4_2_default.txt"
status: notes written, not yet taught or practised
---
# A worked hypothesis test: the paper cutter

**The question:** a machine should cut paper 216 mm wide. A sample of 50 sheets averages 216.007 mm. The standard deviation of widths is known to be 0.023 mm. Has the machine drifted out of alignment?
**The answer:** compute $z=\dfrac{\bar x-\mu_0}{\sigma/\sqrt n}=\dfrac{216.007-216}{0.023/\sqrt{50}}=2.152$. That is more than 1.645 standard errors above the target, so at the 5% level **reject $H_0$**: the machine has drifted.

> [!tip] The one idea
> **The test statistic is "how many standard errors is my sample mean from the benchmark?"** Then you only compare that one number with a cut-off. Right-tailed, two-tailed, p-value, confidence interval are four ways of dressing the same comparison.

Video length 11:41. Timestamps are `hh:mm:ss` in `Sec 4_2_default.txt`. Slides 29–45 were read from video frames. Previous note: [[31 Hypothesis testing concepts]]; the lecturer suggests rewatching that one after this (00:00:18).

> [!note] Not from the lecture
> Items marked "(mine)" and the practice questions are mine, checked in Python. Captions have recognition errors: where audio and slides disagree I use the slides.

## Part 1 — The problem (00:00:04–00:01:33)

Slide 31 (the Hammermill Company, paper for laser printers):

| Given | Value |
|---|---|
| Target width (benchmark) $\mu_0$ | 216 mm |
| Known population standard deviation $\sigma$ | 0.023 mm |
| Sample size $n$ | 50 sheets chosen at random |
| Sample mean $\bar x$ | 216.0070 mm |
| Significance level $\alpha$ | 0.05 (5%) |

"The cut can potentially go out of alignment, so that needs to be constantly checked" (00:00:44). The mean is very close to the ideal, but is it *too* far to be chance?

The lecturer names this: "an example of testing for a mean with a **known population variance**" (00:01:37). That is the only test statistic covered in this module (00:03:18).

## Part 2 — The test statistic (00:01:33–00:03:18)

Slide 29:

$$z_{\text{calc}}=\frac{\bar x-\mu_0}{\sigma_{\bar x}}=\frac{\bar x-\mu_0}{\sigma/\sqrt n}$$

| Piece | Name | Here |
|---|---|---|
| $\bar x$ | sample mean | 216.007 |
| $\mu_0$ | hypothesised mean (the benchmark) | 216 |
| $\sigma/\sqrt n$ | standard error of the sample mean ([[30 Sampling and estimation]]) | $0.023/\sqrt{50}$ |

**Why it works** (00:01:58–00:03:12). If the null is true, a sample mean "should be near $\mu_0$, and therefore the test statistic should be near zero" (slide 29). Repeat the experiment many times and $z$ would follow the standard normal curve (mean 0, standard deviation 1) from [[29 Continuous distributions]]. So the question becomes: **is my $z$ an outlier for a standard normal?**

## Part 3 — Three ways to place the cut-off (00:03:18–00:04:27)

The same $z$ can be compared in three set-ups (from [[31 Hypothesis testing concepts]] Part 10 and slides 25–26):

| Test | Reject $H_0$ when… | Critical value at $\alpha=0.05$ | Tail areas |
|---|---|---|---|
| **Right-tailed** | $z$ is too high | $z_{0.05}=+1.645$ | 0.05 on the right |
| **Left-tailed** | $z$ is too low | $-1.645$ | 0.05 on the left |
| **Two-tailed** | $z$ is far in *either* direction | $\pm1.96$ | 0.025 in each tail |

"The areas all add up to the same value… we just split it for the two tails so that the area is equal to the full alpha" (00:04:13–00:04:27).

Where the numbers come from (from [[29 Continuous distributions]]): 5% in one tail means the area from 0 to $z$ is $0.4500$, which is $z=1.645$. For two tails, 2.5% in each means $0.4750$ from 0, which is $z=1.96$.

## Part 4 — Example 1: right-tailed (00:04:27–00:06:19)

The question asks: "does the sample show the paper average to be **greater than** target?" We don't care if it's less. So: right-tailed.

**The five steps** the slides follow (steps 1–4 are computed; step 5 is what you do about it):

| Step | What | Here (slide 31, 33) |
|---|---|---|
| 1. State the hypotheses | $H_0$ and $H_1$ | $H_0:\mu\le216$   $H_1:\mu>216$ |
| 2. Specify the decision rule | choose $\alpha$, find the critical value | $\alpha=0.05$ → $z_{0.05}=1.645$. **Reject $H_0$ if $z_{\text{calc}}>1.645$**, otherwise do not reject |
| 3. Calculate the test statistic | plug in | below |
| 4. Make the decision | compare with the cut-off | below |
| 5. Take action | company's choice | recalibrate the machine |

**Step 3, one operation per line:**

| Line | Working | Value |
|---|---|---|
| Difference from target | $216.007-216$ | $0.007$ |
| Standard error | $0.023\div\sqrt{50}=0.023\div7.071$ | $0.003253$ (the lecturer rounds to 0.003) |
| $z_{\text{calc}}$ | $0.007\div0.003253$ | **2.152** |

**Step 4:** $2.152>1.645$. It falls in the rejection region on the right. Reject $H_0$: the machine "is not calibrated correctly, it's gone out of alignment" (00:06:12–00:06:19).

```text
         do not reject H₀                  reject H₀
   ────────────────────────────────┬──────────────────
   -3   -2   -1    0    1         1.645       2.152 ▼  3
                                     ▲ critical value
```

**Step 5** is outside statistics: "it's up to the company; maybe they will need to recalibrate everything" (00:06:32).

## Part 5 — Example 2: two-tailed (00:06:19–00:07:53)

More realistically a cutter can drift **either way**, too narrow or too wide (00:06:42). So:

$$H_0:\mu=216\qquad H_1:\mu\ne216$$

Slide 40: "Nothing in the computation of the test statistic changes. It's just the threshold, the critical value, that has changed."

| | Example 1 | Example 2 |
|---|---|---|
| Test | right-tailed | **two-tailed** |
| $z_{\text{calc}}$ | 2.152 | 2.152 (same) |
| Reject if | $z>1.645$ | $z<-1.96$ **or** $z>1.96$ |
| Decision | reject | **reject** ($2.152>1.96$) |

The cut-off moved further out because 5% is now shared between two tails, but 2.152 is still beyond it. "The sample mean differs significantly from the desired target width at $\alpha=.05$ in a two-tailed test."

## Part 6 — The p-value approach: same decision, different scale (00:07:53–00:10:29)

**Plain words first:** the *p-value* is the probability of getting a result **at least as extreme as the one you got, if the null were true**.

The lecturer's contrast (00:08:24–00:09:17):

| Approach | Compare… | On the scale of… |
|---|---|---|
| Critical value | $z_{\text{calc}}$ with the critical $z$ | the $x$-axis (z-scores) |
| **p-value** | the tail **area** beyond $z_{\text{calc}}$ with $\alpha$ | probability (areas) |

**Working, slide 44** (two-tailed):

| Step | Working | Value |
|---|---|---|
| One tail beyond 2.152 | $P(Z>2.152)$ | $0.0157$ |
| Both tails | $2\times0.0157$ | $\mathbf{p=0.0314}$ |

Meaning (slide 44): "a result as extreme as 2.152 would arise about **3.14 percent of the time by chance alone if the null hypothesis were true**."

**Decision rule:** compare $p$ with $\alpha$. $0.0314<0.05$, so **reject**. Same answer as before (00:10:12–00:10:22). "It's precisely the same computation and decision… but the areas have a bit more meaning to them" (00:10:22–00:10:36).

> [!note] Audio slip
> At 00:08:57 the captions say "2.952" and at 00:09:31 "-2.2". The slide value is **2.152**.

For the **one-tailed** version (mine): $p=P(Z>2.152)=0.0157<0.05$, also reject.

## Part 7 — The confidence-interval approach (00:10:29–end)

Slide 45: a two-tailed test at 5% is the same as asking whether the **95% confidence interval for the mean contains the hypothesised mean**. Centre the interval on the **sample mean** instead of the target:

$$\bar x\pm z_{\alpha/2}\frac{\sigma}{\sqrt n}=216.0070\pm1.960\times\frac{0.0230}{\sqrt{50}}=[216.001,\ 216.013]$$

(The slide rounds to 3 decimals; mine: $216.0006$ to $216.0134$.) **216 is not inside the interval**, so reject $H_0:\mu=216$.

> "It's entirely equivalent… you get to the same result… there are different ways to go about it." (00:11:33)

## Summary: one answer, four routes

| Route | Number to compare | Cut-off | Result |
|---|---|---|---|
| Critical value, right-tailed | $z=2.152$ | 1.645 | reject |
| Critical value, two-tailed | $z=2.152$ | $\pm1.96$ | reject |
| p-value, two-tailed | $p=0.0314$ | $\alpha=0.05$ | reject ($p<\alpha$) |
| Confidence interval | is 216 inside $[216.001,216.013]$? | — | no → reject |

> [!warning] Common slips
> - **Forgetting $\sqrt n$** in the standard error: using $\sigma$ instead of $\sigma/\sqrt n$ gives $z=0.3$ here instead of 2.15. Check: more data should make the same difference more convincing.
> - **Using the right-tail cut-off (1.645) for a two-tailed test**, or 1.96 for a one-tailed one.
> - **Subtracting the wrong way round.** It's (sample mean) $-$ (benchmark).
> - **Forgetting to double the one-tail area** for a two-tailed p-value.
> - **Reading $p=0.0314$ as "3% chance the null is true".** It is the chance of a result this extreme *given* the null is true.
> - **Mixing up the direction of the decision:** *small* $p$ (below $\alpha$) means reject.
> - **Writing "accept $H_0$"** when the result is "fail to reject".
> - **Deciding the tail after seeing which way the sample mean fell.** Choose the test first ([[31 Hypothesis testing concepts]] Part 4).

## Practice

> [!note] Not from the lecture
> New revision questions using the lecture's ideas, with new numbers (answers checked in Python). Use $\alpha=0.05$ unless stated.

**1. Fill the blanks: $z_{\text{calc}}=\dfrac{\bar x-\_\_\_\_}{\_\_\_\_/\sqrt n}$.**

> [!success]- Answer
> $z=\dfrac{\bar x-\mu_0}{\sigma/\sqrt n}$.

**2. A filling machine should average $\mu_0=500$ ml. Known $\sigma=2$ ml. A sample of $n=25$ has $\bar x=500.9$. Find the standard error and $z_{\text{calc}}$.**

> [!success]- Answer
> Standard error $=2/\sqrt{25}=0.4$. $z=\dfrac{500.9-500}{0.4}=2.25$.

**3. Using question 2, run the right-tailed test ($H_1:\mu>500$) and state the decision.**

> [!success]- Answer
> Critical value $1.645$. $2.25>1.645$, so reject $H_0$: the machine is overfilling. ($p=0.0122$.)

**4. Same data, but the worry is either direction. Write the hypotheses and decide.**

> [!success]- Answer
> $H_0:\mu=500$, $H_1:\mu\ne500$. Reject if $|z|>1.96$. $2.25>1.96$, so reject. Two-tailed $p=2\times0.0122=0.0244<0.05$.

**5. A different sample has $\bar x=500.5$ ($n=25$, $\sigma=2$). Do you reject the right-tailed null?**

> [!success]- Answer
> $z=\frac{0.5}{0.4}=1.25<1.645$. Fail to reject $H_0$ (one-tailed $p=0.1056$). The 0.5 ml excess is consistent with chance.

**6. Spot the slip: "$z=\dfrac{500.9-500}{2}=0.45$, so I fail to reject."**

> [!success]- Answer
> The denominator should be the standard error $\sigma/\sqrt n=0.4$, not $\sigma=2$. Correct $z=2.25$, and the decision is reject.

**7. Using $\bar x=500.9$, $\sigma=2$, $n=25$, build the 95% confidence interval and say what it tells you about the test.**

> [!success]- Answer
> $500.9\pm1.96\times0.4=[500.116,\ 501.684]$. It doesn't contain 500, so reject $H_0:\mu=500$ (consistent with question 4).

**8. Explain in one sentence why the critical value is $\pm1.96$ for a two-tailed test but $1.645$ for a right-tailed one, both at $\alpha=0.05$.**

> [!success]- Answer
> In the two-tailed test the 5% is split into 2.5% per tail (area from 0 of 0.4750 → 1.96); in the right-tailed test all 5% goes in one tail (area from 0 of 0.4500 → 1.645).

**9. A left-tailed test of $H_0:\mu\ge500$ uses $\bar x=499.2$, $\sigma=2$, $n=25$. Decide.**

> [!success]- Answer
> $z=\frac{499.2-500}{0.4}=-2.0$. Critical value $-1.645$. $-2.0<-1.645$, so reject $H_0$ ($p=0.0228$).

**10. Re-do the lecture's test but with $n=200$ and the same $\bar x=500.9$, $\sigma=2$ (the machine of question 2). What happens to $z$, and why?**

> [!success]- Answer
> Standard error $=2/\sqrt{200}=0.1414$; $z=\frac{0.9}{0.1414}=6.36$. A larger sample shrinks the standard error, so the same difference becomes much more convincing.

**11. What does $p=0.0314$ mean in the paper example? Say what it does *not* mean.**

> [!success]- Answer
> If the true mean were really 216 mm, about 3.14% of samples of 50 sheets would give a mean at least as far from 216 as ours (in either direction). It is not the probability that the null is true.

**12. In the paper example, a different manager chooses $\alpha=0.01$ (two-tailed). Do you still reject? (Use $p=0.0314$.)**

> [!success]- Answer
> No. $0.0314>0.01$, so fail to reject at the 1% level. A stricter $\alpha$ demands stronger evidence ([[31 Hypothesis testing concepts]] Part 8).

## Next

[[33 Correlation test and simple regression]] (the same test, applied to a correlation coefficient). Earlier: [[31 Hypothesis testing concepts]].
