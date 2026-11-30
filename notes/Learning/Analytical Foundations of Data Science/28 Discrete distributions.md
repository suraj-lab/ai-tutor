---
topic: Analytical Foundations of Data Science (BUCI091H7), Statistics 3.1, random variables, discrete distributions, expected value and variance, uniform and binomial distributions
lecture: "lectures/BUCI091H7/Sec 3_1_default.txt"
status: notes written, not yet taught or practised
---
# Discrete distributions

**The question:** an MBA course has 65 places and the university offers 80, knowing 75% of people who are offered a place turn up. What is the chance more than 65 turn up?
**The answer:** treat "how many turn up" as a **random variable** $X$, give every value it can take a probability (a **distribution**), and use a named distribution when the situation fits one. Here it is the **binomial** (80 tries, each with a 0.75 chance). The lecture builds the tools; it doesn't finish this particular question.

> [!tip] The one idea
> **A distribution is a table of "value → probability" whose probabilities add to 1.** Once you have the table you can find the average (weight each value by its probability), the spread, and the chance of any group of values (add the rows).

Video length 30:36. Timestamps are `hh:mm:ss` in `Sec 3_1_default.txt`. Slides 4–31 were read from video frames. Previous statistics note: [[26 Bayes theorem and counting]]. Counting ideas ($n!$, combinations) come from [[26 Bayes theorem and counting]] Parts 9–10.

> [!note] Not from the lecture
> The checks marked "(mine)", the extra variants of the examples and the practice questions are mine (checked in Python). Captions have recognition errors; where the audio and the slide disagree I use the slide and say so.

## Part 1 — What a random variable is (00:00:03–00:02:34)

**Plain words first:** a *random variable* is a rule that turns what happens in the real world into a number. It's written with a capital letter ($X$). The particular numbers it can take are lowercase ($x$). "Discrete" means the values can be counted (0, 1, 2, …).

> "It is a function that maps [events] onto numbers, and it's always denoted as a capital letter." (00:00:28)

**Why bother:** it is "an overblown sort of definition" but it is the step that lets us do arithmetic on real-world events (00:00:58).

Slide 4 gives three decision problems and the variable for each:

| Real-world problem | The random variable $X$ | Values |
|---|---|---|
| MBA: 80 offers, 75% accept, 65 places | number of admitted students who enrol | $0,1,2,\dots,80$ |
| Call centre handles ≤ 5 orders a minute; mean arrival rate 3.5 | number of phone calls in a minute | $0,1,2,\dots$ |
| Steel: 0.01 defects per metre; reject if > 10 in 500 m | number of defects in 500 m | $0,1,2,\dots$ |

(The lecturer leaves the last two for you to pause and read, 00:02:28.)

## Part 2 — A distribution and its two rules (00:02:34–00:04:07)

A **discrete probability distribution** gives each possible value of $X$ a probability. Slide 5 gives the two rules ("it must follow the rules of probability defined in the previous lecture", [[24 Rules of probability]]):

$$0 \le P(x_i) \le 1 \quad\text{(each value)} \qquad\qquad \sum_{i=1}^{n} P(x_i) = 1 \quad\text{(all values together)}$$

Why the second rule: "one of those events has to occur" (00:03:02).

**Merging is allowed; double counting isn't** (00:03:11–00:04:07). Several real-world outcomes may be given the same number (merge them), but one outcome can't get two different numbers. The lecturer links this to last week's postbox example, where several states were merged by "how many got the right letter" ([[23 Probability basics]]).

> [!tip] The balance check
> Every value is a slice of one pie. Slices can't be negative or bigger than the pie, and together they must make the whole pie.

## Part 3 — Two small examples: a die and three coins (00:04:07–00:06:49)

**Die** (00:04:07–00:05:06): the dots on top are the real-world thing; they are mapped onto the numbers 1 to 6. All six are equally likely, so each gets $\tfrac{1}{6}$.

**Three fair coin flips** (slide 8, 00:05:13–00:06:49). Eight equally likely outcomes ($2\times2\times2$). Let $X$ be the number of heads. Group the outcomes by that number:

| Outcomes | $x$ | $P(x)$ |
|---|---|---|
| TTT | 0 | 1/8 |
| HTT, THT, TTH | 1 | 3/8 |
| HHT, HTH, THH | 2 | 3/8 |
| HHH | 3 | 1/8 |
| | total | **1** |

When several outcomes share one number, **add their probabilities** (00:06:13): $3 \times \tfrac{1}{8} = \tfrac{3}{8}$. The slide's note: the values of $X$ need not be equally likely; they only have to add to 1. This is "our first actual probability distribution function" (00:06:34).

```text
P(x)
3/8 |      ██    ██
    |      ██    ██
1/8 |  ██  ██    ██    ██
    +--0---1----2-----3--   number of heads
```

## Part 4 — PDF and CDF (00:06:49–00:08:04)

Two ways to display the same distribution (slide 9):

| Name | Written | It tells you | Shape |
|---|---|---|---|
| **Probability distribution function (PDF)** | $P(X = x)$ | chance of *exactly* this value | bars of any height |
| **Cumulative distribution function (CDF)** | $P(X \le x)$ | chance of *this value or less* | steps that only go up, ending at 1 |

> "The bars can't get any smaller… it's a non-decreasing function. And once you get all the way to the very end… it has to sum to one." (00:07:29–00:07:54)

Three-coin CDF (mine): $P(X\le0)=\tfrac18$, $P(X\le1)=\tfrac48$, $P(X\le2)=\tfrac78$, $P(X\le3)=1$. Each CDF value is a running total of the PDF values.

> [!note] Not from the lecture
> The slides call the first one a "probability *distribution* function"; many books call it a *mass* function for discrete values. Same thing here.

## Part 5 — The average of a distribution: expected value (00:08:04–00:10:43)

Weight each value by its probability and add:

$$E(X) = \mu = \sum_{\text{all } x} x\,P(x)$$

Why there is no "divide by the total": an ordinary weighted average divides by the sum of the weights, but here the weights are probabilities and add to 1, so the division does nothing (00:08:22–00:08:47).

**Slide 11, Sunday emergency calls.** Pencil-and-paper layout: one column for $x$, one for $P(x)$, one for $x\,P(x)$, then add the last column.

```text
 x    P(x)    x·P(x)
 0    0.05    0.00
 1    0.10    0.10
 2    0.30    0.60
 3    0.25    0.75
 4    0.20    0.80
 5    0.10    0.50
     -----   ------
     1.00    2.75   ← E(X)
```

So the expected number of call-outs is **2.75**. The lecturer's points (00:10:03–00:10:43): the probabilities add to 1 (check it); the average doesn't have to be a value you can actually observe ("you don't get three quarters of a call-out"); over a year, the weekly counts would average close to 2.75.

> [!note] Audio slip
> The captions read the table as "point three, point two…". The slide has $P(3)=0.25$ and $P(4)=0.20$.

## Part 6 — The spread: variance (00:10:43–00:13:15)

$$\operatorname{Var}(X)=\sigma^2=\sum_{\text{all }x}(x-\mu)^2\,P(x) \qquad\qquad \sigma=\sqrt{\sigma^2}$$

Distance from the mean, squared, weighted by probability, added up. Again no division, because the weights add to 1 (00:10:56).

**Slide 14, Bay Street Inn (seven rooms, February).** One column per step, then add the last:

| $x$ | $P(x)$ | $xP(x)$ | $x-\mu$ | $(x-\mu)^2$ | $(x-\mu)^2P(x)$ |
|---|---|---|---|---|---|
| 0 | .05 | 0.00 | −4.71 | 22.1841 | 1.109205 |
| 1 | .05 | 0.05 | −3.71 | 13.7641 | 0.688205 |
| 2 | .06 | 0.12 | −2.71 | 7.3441 | 0.440646 |
| 3 | .10 | 0.30 | −1.71 | 2.9241 | 0.292410 |
| 4 | .13 | 0.52 | −0.71 | 0.5041 | 0.065533 |
| 5 | .20 | 1.00 | +0.29 | 0.0841 | 0.016820 |
| 6 | .15 | 0.90 | +1.29 | 1.6641 | 0.249615 |
| 7 | .26 | 1.82 | +2.29 | 5.2441 | 1.363466 |
| **Total** | **1.00** | **$\mu=4.71$** | | | **$\sigma^2=4.2259$** |

- Mean: 4.71 rooms. Standard deviation: $\sqrt{4.2259}\approx 2.06$ (mine; the lecturer says only "quite a bit of spread", 00:12:44).
- **Mode** (most likely value) needs no calculation: look for the tallest bar, which is 7 rooms at 0.26 (00:12:55).
- Reading: "very likely we could have very few rooms rented or fully booked" (00:13:05). Mean 4.71 is *not* where the peak is.

(Mine: the Sunday-calls table gives $\sigma^2 = 1.6875$, $\sigma \approx 1.30$.)

## Part 7 — The uniform distribution (00:13:15–00:17:08)

**Plain words:** every value is equally likely. The fair die is the example.

| Property | Discrete uniform from $a$ to $b$ |
|---|---|
| Parameters | $a$ = lower limit, $b$ = upper limit |
| Each value's probability | $\dfrac{1}{b-a+1}$ |
| CDF at $x$ | $\dfrac{x-a+1}{b-a+1}$ |
| Mean | $\dfrac{a+b}{2}$ |
| Standard deviation | $\sqrt{\dfrac{(b-a+1)^2-1}{12}}$ |
| Excel | `=RANDBETWEEN(a,b)` |

**Where the "+1" comes from** (00:14:51–00:15:15): for a die, $b-a=6-1=5$, but there are *six* values, because both ends are included. So count $b-a+1$ values and each gets one share.

**Die check (mine and the lecture's 3.5):** mean $=\frac{1+6}{2}=3.5$ (00:16:43); $\sigma=\sqrt{(36-1)/12}\approx1.71$. The lecturer plugs in "using the formula" without a derivation and says he is "not going to look into how we got that" (00:15:41).

The CDF of the die: $P(X\le 6)=1$, $P(X\le5)=\tfrac56$, … down to $P(X\le1)=\tfrac16$, "the same as the value for the PDF at 1" (00:14:01–00:14:22).

The die could be numbered 12 to 18 instead; only $a$ and $b$ change (00:14:35).

## Part 8 — Bernoulli experiments: the building block (00:17:08–00:19:44)

**Plain words first:** a *Bernoulli experiment* is a trial with **only two outcomes**. One outcome is called a **success** ($X=1$), the other a **failure** ($X=0$). The chance of success is $\pi$ ("pi", not the 3.14); the chance of failure is $1-\pi$, so $P(0)+P(1)=(1-\pi)+\pi=1$ (slide 20).

> "Success doesn't mean genuine success in a moral sense. It's just the outcome that you're most interested in." (00:18:07)

Examples: a possibly weighted coin (heads = success); inspecting a jet turbine blade, where **finding a crack is the "success"** (00:19:01).

**One rule:** $\pi$ "remains the same for each trial" (slide 20, 00:18:36): you don't change the coin.

## Part 9 — The binomial distribution (00:19:44–00:24:27)

**Plain words:** do $n$ Bernoulli trials and count how many successes. Two parameters: $n$ (how many trials) and $\pi$ (chance of success on each).

Slide 23:

| Property | Binomial |
|---|---|
| Parameters | $n$ trials, $\pi$ chance of success |
| PDF | $P(X=x)=\dfrac{n!}{x!\,(n-x)!}\,\pi^{x}\,(1-\pi)^{n-x}$ |
| Excel PDF / CDF | `=BINOM.DIST(x, n, π, 0)` / `=BINOM.DIST(x, n, π, 1)` |
| Domain | $x=0,1,2,\dots,n$ |
| Mean | $n\pi$ |
| Standard deviation | $\sqrt{n\pi(1-\pi)}$ |
| Comment | skewed right if $\pi<.50$, skewed left if $\pi>.50$, symmetric if $\pi=.50$ |

**The formula in three parts** (00:21:00–00:23:00) — the lecturer's intuition, "we won't derive it":

$$\underbrace{\frac{n!}{x!\,(n-x)!}}_{\text{how many orders}}\;\times\;\underbrace{\pi^{x}}_{\text{the }x\text{ successes}}\;\times\;\underbrace{(1-\pi)^{n-x}}_{\text{the }n-x\text{ failures}}$$

(captions tidied) "We just take literally that the first $x$ are successes and the remaining $n-x$ are failures. What's the probability of *that sequence*? Multiplied by all possible combinations of that sequence" (00:22:36–00:23:00). The first part is the number of combinations from [[26 Bayes theorem and counting]].

**Lecture illustration, with numbers (00:21:36–00:22:36):** a coin weighted $0.7$ towards heads, flipped $n=10$ times, $x=5$ heads.

| Piece | Meaning here | Value |
|---|---|---|
| $\dfrac{10!}{5!\,5!}$ | ways to choose which 5 of the 10 flips are heads | 252 |
| $0.7^{5}$ | five heads | 0.16807 |
| $0.3^{5}$ | five tails | 0.00243 |
| **Product** | $P(X=5)$ | **0.1029** (mine) |

Also (mine): mean $=10\times0.7=7$, standard deviation $=\sqrt{10\times0.7\times0.3}\approx1.45$.

**Shape** (00:23:59–00:24:27): $\pi=.5$ is symmetric; $\pi<.5$ piles up on the left with a tail to the right (skewed right); $\pi>.5$ is the mirror image.

> [!note] Audio slip
> At 00:23:17–00:23:36 the caption says "the final value zero one gives you the seed for the PDF" and "standard deviation… and times pi times one minus pi"; the slide has `=BINOM.DIST(x,n,π,0)` for the PDF and $\sqrt{n\pi(1-\pi)}$.

## Part 10 — Using it: the oil change shop (00:24:30–00:27:00)

Slide 24. Cars are "late" or "not late". $X$ = number of late cars out of the day's cars. Historically $P(\text{late})=\pi=0.10$. Today $n=12$ cars; what is the chance that **exactly 2** are late?

$$P(X=2)=\frac{12!}{2!\,(12-2)!}\,(0.10)^{2}\,(0.90)^{10}=0.2301$$

"Almost a quarter of the time you'll be getting precisely two cars being serviced late" (00:26:06). The slide writes $(1-10)^{12-2}$; that is a typo for $1-.10$ (the lecturer spots a missing point, 00:25:47).

**The checklist that says "binomial"** (00:26:20–00:27:00):

1. $n$ trials, fixed in advance.
2. Only two outcomes each time (success / failure).
3. Same $\pi$ each time.
4. Trials are **independent**: "the fact that one trial has failed doesn't make it more likely that the subsequent one will be" (00:26:40).
5. $\pi$ is usually *estimated* from past data.

Slide 27: find binomial probabilities by the formula, by the tables in the course text appendix, or by software (Excel, R, Python).

## Part 11 — "At most" and "at least" (00:27:06–00:30:28)

**Slide 29: uninsured patients.** In US emergency rooms, 20% lack insurance. Sample $n=4$ patients; "success" = uninsured, $\pi=0.2$. Here is the whole distribution (formula or `BINOM.DIST`):

| $x$ | PDF $P(X=x)$ | CDF $P(X\le x)$ |
|---|---|---|
| 0 | 0.4096 | 0.4096 |
| 1 | 0.4096 | 0.8192 |
| 2 | 0.1536 | 0.9728 |
| 3 | 0.0256 | 0.9984 |
| 4 | 0.0016 | 1.0000 |

- **Exactly 2:** read the PDF column, **0.1536** (15.36%) (00:28:18).
- **At most 2** ($X\le2$): "just simply sum them", or read the CDF directly, **0.9728** (00:28:39–00:29:03). The captions say ".974"; the slide's value is 0.9728.
- **At least 2** ($X\ge2$): "at least" means "2 or more". It is the **complement** of "1 or fewer" (slide 31, [[24 Rules of probability]] Part 3):

$$P(X\ge2)=1-P(X\le1)=1-0.8192=0.1808$$

> (captions tidied) "You want at least two. It means greater than or equal to two. So here, if it's less than two, it's zero, one… fewer than two, more than two, everything but two — we compute the value and one minus it." (00:30:03–00:30:21)

| Words | Symbols | How to get it |
|---|---|---|
| exactly 2 | $X=2$ | PDF at 2 |
| at most 2, no more than 2 | $X\le2$ | CDF at 2 |
| fewer than 2 | $X\le1$ | CDF at 1 |
| at least 2, two or more | $X\ge2$ | $1-$ CDF at 1 |
| more than 2 | $X\ge3$ | $1-$ CDF at 2 |
| everything but 2 | $X\ne2$ | $1-$ PDF at 2 |

Check with a number: all rows of the PDF sum to $0.4096+0.4096+0.1536+0.0256+0.0016=1.0000$.

> [!warning] Common slips
> - **Probabilities that don't sum to 1**, or one that is negative or above 1. Check the total before using a table.
> - **Mixing up PDF and CDF.** "Exactly" is the PDF; "at most" is the CDF.
> - **Off by one on "at least"/"more than".** $P(X\ge2)=1-P(X\le1)$, not $1-P(X\le2)$. The CDF at 2 includes 2.
> - **Forgetting the number of orders** in the binomial: $\pi^x(1-\pi)^{n-x}$ alone is the chance of *one particular sequence*.
> - **Using the binomial when trials aren't independent** or when $\pi$ changes between trials.
> - **Dividing by $n$ in the expected value or variance.** Not needed; the probabilities already add to 1.
> - **Uniform "+1".** $b-a$ is one less than the number of values.

## Practice

> [!note] Not from the lecture
> New revision questions using the lecture's ideas. All answers were checked in Python.

**1. What two rules must the probabilities of a discrete distribution follow?**

> [!success]- Answer
> Each is between 0 and 1, and together they add to 1.

**2. Three fair coins are flipped. What is $P(X=2)$ where $X$ is the number of heads?**

> [!success]- Answer
> $\tfrac38$. Three of the eight equally likely outcomes (HHT, HTH, THH) have two heads.

**3. Spot the error: someone gives a distribution of $x=1,2,3$ with $P=0.5,\ 0.4,\ 0.3$.**

> [!success]- Answer
> The probabilities add to $1.2$, not 1. It isn't a probability distribution.

**4. Find $E(X)$ and $\operatorname{Var}(X)$ for $x=0,1,2$ with $P=0.2,\ 0.5,\ 0.3$.**

> [!success]- Answer
> $E(X)=0(0.2)+1(0.5)+2(0.3)=1.1$. Variance: $(0-1.1)^2(0.2)+(1-1.1)^2(0.5)+(2-1.1)^2(0.3)=0.242+0.005+0.243=0.49$ (so $\sigma=0.7$).

**5. A fair die is rolled. What is $P(X\le4)$ and which function (PDF or CDF) gives it?**

> [!success]- Answer
> $\tfrac46=\tfrac23$. It is the CDF at 4: a running total of $\tfrac16$ four times.

**6. A uniform distribution runs from 1 to 6 (a die). What are its mean and standard deviation?**

> [!success]- Answer
> Mean $=\frac{1+6}{2}=3.5$. $\sigma=\sqrt{\frac{(6-1+1)^2-1}{12}}=\sqrt{\frac{35}{12}}\approx1.71$.

**7. Fill the blank: for the binomial with $n=3$, $\pi=0.5$, $P(X=2)=\dfrac{3!}{2!\,1!}(0.5)^2(0.5)^{1}=$ ______.**

> [!success]- Answer
> $3\times0.25\times0.5=0.375=\tfrac38$, which matches the three-coin table.

**8. In the uninsured-patients example ($n=4$, $\pi=0.2$), what is the probability that at most 1 patient is uninsured?**

> [!success]- Answer
> $0.8192$ (the CDF at 1): $0.4096+0.4096$.

**9. In the same example, what is $P(X\ge3)$?**

> [!success]- Answer
> $1-P(X\le2)=1-0.9728=0.0272$. (Check: $0.0256+0.0016=0.0272$.)

**10. A shop's delivery is late 30% of the time, independently. Of 5 deliveries, what is the probability exactly 1 is late?**

> [!success]- Answer
> $\frac{5!}{1!\,4!}(0.3)^1(0.7)^4=5\times0.3\times0.2401=0.3602$ (to 4 decimal places).

**11. With $n=12$ cars and $\pi=0.10$, what are the mean and standard deviation of the number of late cars?**

> [!success]- Answer
> Mean $n\pi=1.2$. $\sigma=\sqrt{12\times0.1\times0.9}=\sqrt{1.08}\approx1.04$.

**12. Someone says "at least 2 patients" means $1-P(X\le2)$. Explain why that is a slip and fix it.**

> [!success]- Answer
> The CDF at 2 already includes $X=2$, so it throws away "exactly 2", which "at least 2" wants to keep. Use $1-P(X\le1)=1-0.8192=0.1808$.

## Next

[[29 Continuous distributions]] (the same ideas when the variable can take any value in a range, ending with the normal distribution). Earlier: [[26 Bayes theorem and counting]].
