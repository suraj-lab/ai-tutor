---
topic: Analytical Foundations of Data Science (BUCI091H7), Statistics 4.1, hypothesis testing, null and alternative, decision rule, Type I and II errors, alpha and beta, one- and two-tailed tests, critical value
lecture: "lectures/BUCI091H7/Sec 4_1_default.txt"
status: notes written, not yet taught or practised
---
# Hypothesis testing: the concepts

**The question:** a machine is supposed to run at 60 degrees. The average of this week's readings is 62. Is that real drift, or just the random wobble you'd expect from sampling?
**The answer:** write down two competing statements in advance, the **null** ("nothing has changed") and the **alternative**, pick how unlikely a result must be before you'll call it "not just chance" (the **significance level** $\alpha$), then collect data and ask whether it is *too extreme to be consistent with the null*. If it is, **reject the null**. If not, **fail to reject** it.

> [!tip] The one idea
> **You never prove the null. You ask: if the null were true, how surprising is my data?** Too surprising: reject. Not that surprising: you simply have no grounds to reject. It is a court case: "not guilty" doesn't mean "proved innocent".

Video length 21:00. Timestamps are `hh:mm:ss` in `Sec 4_1_default.txt`. Slides 1–27 were read from video frames. The lecturer says to watch this one, then the worked example, then come back to it (00:00:10–00:00:34). Next note: [[32 Hypothesis test worked example]].

> [!note] Not from the lecture
> Items marked "(mine)" and the practice questions are mine, checked where they involve numbers. Captions have recognition errors.

## Part 1 — What hypothesis testing is (00:00:01–00:01:43)

It is "a way of how to create questions and get evidence in order to make decisions in a formal way" (00:00:34). There are always **two statements**:

| | Name | Symbol | Court case |
|---|---|---|---|
| 1 | **Null hypothesis** | $H_0$ | the defendant is innocent |
| 2 | **Alternative hypothesis** | $H_1$ | the defendant is guilty |

We gather evidence **not to prove guilt but to reject the null**: to show the evidence "is not consistent with a person being innocent" (00:01:12–00:01:26).

> "That's the kind of technical difference between innocent until proven guilty, which is not what's going on here." (00:01:26)

**A business version** (00:01:43–00:02:18), A/B testing: two versions of a website. $H_0$: it makes no difference which one people use; they engage equally. $H_1$: engagement differs. Evidence decides whether to change the site.

## Part 2 — The steps: an ongoing process (00:02:18–00:04:22)

Slide 5 draws a loop. Write the hypothesis in a way you can *test with data*, gather data, summarise it as one number (the **test statistic**), calibrate it, decide, then use what you learned for a new idea.

```text
        Get idea
       ↗         ↘
Revise your      Formulate
   ideas          hypotheses
     ↑               ↓
 Make a           Gather
 decision          data
       ↖         ↙
       Find test statistic
```

| Step | In words |
|---|---|
| Formulate | state $H_0$ and $H_1$ very specifically |
| Gather data | measure something informative about the question |
| Test statistic | one number from the data (e.g. the sample mean, standardised) |
| Decide | consistent with $H_0$ → **fail to reject**; so unusual it looks like an outlier → **reject** |

(00:02:30–00:03:55.) The null and alternative must be **mutually exclusive** (no overlap) and **collectively exhaustive** (together cover every possibility). These are the probability ideas from [[24 Rules of probability]] (00:03:56–00:04:16).

## Part 3 — Notation and two more examples (00:04:22–00:05:29)

$H_0$ ("H-zero") is the null; $H_1$ is the alternative.

| Example | $H_0$ | Evidence | Reject $H_0$ if… |
|---|---|---|---|
| Trial | defendant innocent | exhibits, witnesses | evidence inconsistent with innocence |
| Drug test | no banned substance used | blood test | evidence of a banned substance → assume the person cheated |

## Part 4 — Decide the rule *before* you see the data (00:05:29–00:07:51)

Slide 10: "Before collecting data to compare against the hypothesis, the researcher must specify *how* the evidence will be used to reach a decision about the null hypothesis." In law: "beyond a reasonable doubt".

**Why:** the procedure "is principled and formal but is open to abuse" (00:05:39–00:05:49):

- People who already know the answer they want don't state the null or the cut-off in advance; they look at the data first and then choose a story that fits.
- **P-hacking:** get data with no question, then hunt for any question that produces a rejection. "It's so prevalent that some journals don't even allow hypothesis testing as evidence" (00:06:26–00:06:52).

So specify the whole experiment (questions, null, decision level) **before** the data arrives (00:07:03).

The lecturer says the hard part is everything *before* the data. Collecting it and extracting the statistic is "in some sense the trivial part", and what to **do** after rejecting is outside this lecture (00:07:25–00:07:51).

## Part 5 — "Fail to reject" is not "prove" (00:08:24–00:09:31)

> "We don't say I've collected the evidence and it's consistent with my null, therefore I've proven the null. It's not that way around." (00:08:32)

Think of a scientific theory: it is trusted because many people have tried to show it is false and **failed to reject it**. Someone might design the right experiment tomorrow and overturn it. "There's no sense of proving. It's just failing to reject." So the two decisions are **reject $H_0$** or **fail to reject $H_0$**; never "accept".

## Part 6 — Four outcomes: Type I and Type II errors (00:09:31–00:11:13)

Two possible truths about $H_0$ × two decisions = four cases (slide 14):

| | $H_0$ is true | $H_0$ is false |
|---|---|---|
| **Reject $H_0$** | **Type I error** (false positive) | correct decision |
| **Fail to reject $H_0$** | correct decision | **Type II error** (false negative) |

| Error | In words | Court | Alias |
|---|---|---|---|
| **Type I** | reject the null when it is true | convict an innocent person | false positive |
| **Type II** | fail to reject the null when it is false | free a guilty person | false negative |

Slide 15: "In either case, an incorrect decision was made. We can minimise the chance of error by collecting as much sample evidence as our resources allow and by choosing proper testing procedures." Which error is worse depends on the situation (00:10:09–00:10:42).

*A memory hook (mine):* the "positive" in false positive is "the test says the null is false" (reject).

## Part 7 — The probabilities $\alpha$, $\beta$ and power (00:11:13–00:12:21)

Conditional probabilities ([[24 Rules of probability]], "given"):

| Symbol | Meaning | In words |
|---|---|---|
| $\alpha=P(\text{reject }H_0\mid H_0\text{ true})$ | Type I error rate | chance of a false alarm |
| $\beta=P(\text{fail to reject }H_0\mid H_0\text{ false})$ | Type II error rate | chance of missing a real effect |
| $1-\beta=P(\text{reject }H_0\mid H_0\text{ false})$ | **power** | chance of catching a real effect |

> "We like to have a high power test… when the null is false, we'd like to have a measurement that has a very high probability of rejecting it." (00:12:00)

$\alpha$ is also called the **level of significance**.

## Part 8 — The trade-off between $\alpha$ and $\beta$ (00:12:21–00:13:51)

Slide 19: "Both a small $\alpha$ and a small $\beta$ are desirable. For a given type of test and fixed sample size there is a **trade-off**."

- Make $\alpha$ smaller → the **critical value** is further out → harder to reject → more missed real effects, so $\beta$ **rises**.
- **More data improves both** at once (00:12:21–00:12:38).
- In practice **you choose $\alpha$**. $\beta$ is then "a consequence of the actual distributions involved", how easily the true situation can be told apart from the null (00:13:07–00:13:51).

## Part 9 — What the null is about; where $\mu_0$ comes from (00:13:51–00:15:21)

A **statistical hypothesis** is a statement about a **population parameter**, such as a mean $\mu$ or a proportion $\pi$. The two hypotheses are a mutually exclusive, exhaustive pair about that parameter (00:13:53–00:14:12). The benchmark value is written $\mu_0$ (mean) or $\pi_0$ (proportion), with a subscript zero.

> "These things don't get defined by the evidence. They come from somewhere else." (00:14:23)

Slide 22: $\mu_0$ is "a benchmark based on past experience, an industry standard, a target, or a product specification" and **does not come from a sample**. Example: a machine's working temperature is known to be 60 degrees; the null is "the average is still 60" (00:14:34–00:15:10).

## Part 10 — Three kinds of alternative: the tails (00:15:21–00:18:53)

Slide 23:

| | Left-tailed test | Two-tailed test | Right-tailed test |
|---|---|---|---|
| $H_0$ | $\mu\ge\mu_0$ | $\mu=\mu_0$ | $\mu\le\mu_0$ |
| $H_1$ | $\mu<\mu_0$ | $\mu\ne\mu_0$ | $\mu>\mu_0$ |
| Worry is… | too low | **either** direction | too high |

**The symbol in $H_1$ gives the direction:** "$<$ → left-tailed, $\ne$ → two-tailed, $>$ → right-tailed" (slide 23). The application decides which one to use.

**Example: radon gas** (00:16:06–00:17:20). The safe level is 4.0 picocuries per litre. A tester measures several rooms over several days and takes the average. Lower than 4 is "brilliant"; only *above* 4 is a worry. So the test is **right-tailed**: $H_0:\mu\le4.0$, $H_1:\mu>4.0$. "A value slightly above four could be just random variation… how far away do we want to be from four for us to say this is significantly different" (00:16:45–00:17:20).

## Part 11 — The rejection region and the critical value (00:17:20–00:20:46)

Slides 25–27. The sampling distribution of the sample mean is a bell curve centred on the null value $\mu_0$ ([[30 Sampling and estimation]]).

```text
  Right-tailed            Two-tailed                Left-tailed
      ___                    ___                      ___
     /   \                  /   \                    /   \
  __/     \▓▓__          ▓▓/     \▓▓             __▓▓/     \__
     μ₀  ▲                ▲   μ₀   ▲                ▲   μ₀
   critical value     critical values            critical value
   area α                α/2 each side              area α
```

- The **rejection region** is the shaded tail area that makes up $\alpha$. It is "an extreme outcome" far enough from the centre to be unlikely if $H_0$ were true (slide 25).
- The rest (white) is the **non-rejection region**, with area $1-\alpha$ (slide 26).
- In a two-tailed test, $\alpha$ is **split between the two tails**, $\alpha/2$ each; "the grey areas are all equal in size in all three pictures" (00:18:43–00:18:53).
- The **critical value** is the boundary between "reject" and "do not reject" (slide 27). It is found by choosing $\alpha$ first: the **decision rule** says how extreme the test statistic must be to reject at that $\alpha$.
- A **test statistic** measures the difference between the sample statistic and the hypothesised parameter (slide 26); if it falls in the shaded region, reject $H_0$.

**What $\alpha=0.05$ means** (00:19:32–00:20:11): "a one in 20 chance that a consistent reading will be considered [extreme] and we will reject the null, which means we will get it wrong". One in 20 is one of the standard thresholds.

Slide 27's example: with a normal sampling distribution for a mean, "we might reject $H_0$ if the sample mean differs from $\mu_0$ by more than **1.96** times the standard error (outside the 95% confidence interval for $\mu$)".

**Next:** "In the next video we'll actually put this all together and go through an example" (00:20:41) → [[32 Hypothesis test worked example]].

> [!warning] Common slips
> - **Saying "accept the null."** The result is "fail to reject".
> - **Mixing up Type I and Type II.** Type I = rejecting a *true* null (false alarm). Type II = failing to reject a *false* null (a miss).
> - **Choosing $H_0$ and $\alpha$ after seeing the data** (p-hacking).
> - **Reading $\alpha=0.05$ as "5% chance the null is true".** It is the chance of rejecting *given* the null is true.
> - **Putting the wrong direction in $H_1$.** Ask "which direction is the worry?": above → right-tailed; below → left-tailed; either → two-tailed.
> - **Putting the evidence in the null.** $\mu_0$ comes from a benchmark, not from the sample.
> - **Forgetting the split in a two-tailed test:** $\alpha/2$ in each tail.
> - **Thinking a smaller $\alpha$ is always better.** It raises $\beta$, unless you also increase the sample size.

## Practice

> [!note] Not from the lecture
> New revision questions using the lecture's ideas.

**1. In a court case, what are $H_0$ and $H_1$?**

> [!success]- Answer
> $H_0$: the defendant is innocent. $H_1$: the defendant is guilty. The evidence is used to try to reject $H_0$.

**2. The test result is "consistent with the null". What do you conclude, in the right words?**

> [!success]- Answer
> "Fail to reject $H_0$." It does not prove $H_0$ true; you just have no grounds to reject it.

**3. Classify each: (a) reject a true $H_0$; (b) fail to reject a false $H_0$; (c) reject a false $H_0$.**

> [!success]- Answer
> (a) Type I error (false positive). (b) Type II error (false negative). (c) a correct decision (and this is what "power" is about).

**4. Define $\alpha$, $\beta$ and power with conditional probability.**

> [!success]- Answer
> $\alpha=P(\text{reject }H_0\mid H_0\text{ true})$; $\beta=P(\text{fail to reject }H_0\mid H_0\text{ false})$; power $=1-\beta=P(\text{reject }H_0\mid H_0\text{ false})$.

**5. A machine's mean temperature should be 60. You worry only if it runs hotter. Write $H_0$, $H_1$ and name the test.**

> [!success]- Answer
> $H_0:\mu\le60$, $H_1:\mu>60$. Right-tailed (the "$>$" in $H_1$ points right).

**6. A bottle should hold exactly 500 ml and you worry about too little or too much. Write $H_0$, $H_1$ and name the test.**

> [!success]- Answer
> $H_0:\mu=500$, $H_1:\mu\ne500$. Two-tailed.

**7. With $\alpha=0.05$ in a two-tailed test, how much area goes in each tail?**

> [!success]- Answer
> $\alpha/2=0.025$ in each tail.

**8. Spot the slip: "We failed to reject $H_0$, so we have proved the machine is fine."**

> [!success]- Answer
> Failing to reject is not proof. It means the data are consistent with the machine being fine; a better experiment might still show otherwise.

**9. Why is it a problem to choose your cut-off after looking at the data?**

> [!success]- Answer
> You can pick whatever cut-off gives the answer you want (the lecturer's p-hacking). The decision rule must be fixed *before* the data are collected.

**10. You make $\alpha$ much smaller while keeping the sample size fixed. What happens to $\beta$ and why?**

> [!success]- Answer
> $\beta$ rises. A smaller $\alpha$ pushes the critical value further out, so it is harder to reject even when $H_0$ is false. Only a larger sample can reduce both.

**11. Which error would you most want to avoid in a drug test for an athlete, Type I or Type II? Explain.**

> [!success]- Answer
> Either can be argued, but a Type I error ("cheated" when the athlete didn't) wrongly punishes an innocent person, which is a damaging false positive. The lecture only says the more damaging error depends on the scenario (00:10:24–00:10:42).

**12. Where does the value $\mu_0$ in the null come from?**

> [!success]- Answer
> From outside the sample: a benchmark, a target, a standard, or past experience. It is not computed from the data you are testing.

## Next

[[32 Hypothesis test worked example]]. Earlier: [[30 Sampling and estimation]].
