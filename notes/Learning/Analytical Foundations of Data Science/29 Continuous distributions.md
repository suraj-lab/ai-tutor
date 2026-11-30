---
topic: Analytical Foundations of Data Science (BUCI091H7), Statistics 3.2, continuous random variables, probability density function, continuous uniform, the normal distribution, standardising and the z table
lecture: "lectures/BUCI091H7/Sec 3_2_default.txt"
status: notes written, not yet taught or practised
---
# Continuous distributions

**The question:** John scored 86 in an exam where the class average was 75 and the standard deviation was 7. What fraction of the class did he beat?
**The answer:** turn his score into a **z-score** ($z=\frac{86-75}{7}=1.57$, "1.57 standard deviations above the mean"), then read the area up to 1.57 from the standard normal table: $0.9418$. He beat about 94% of the class.

> [!tip] The one idea
> **For a continuous variable, probability is area, not height.** A single exact value has probability 0, so you always ask about a *range*. Every normal distribution is the same bell shape, so subtract the mean and divide by the standard deviation and you can use one table for all of them.

Video length 22:36. Timestamps are `hh:mm:ss` in `Sec 3_2_default.txt`. Slides 33–60 were read from video frames. Previous note: [[28 Discrete distributions]].

> [!note] Not from the lecture
> Items marked "(mine)" and the practice questions are mine, checked in Python. Captions have recognition errors; where audio and slide disagree I use the slide.

## Part 1 — Why continuous needs a new idea (00:00:03–00:01:46)

**Plain words first:** a *continuous* variable comes from measuring (a time, a speed, a width) and can take **any** value in a range, including decimals. There are infinitely many possible values.

**The die that keeps growing** (00:00:36–00:01:31): a fair die has $\tfrac16$ per face. Double the faces and each face's chance halves:

| Faces | 6 | 12 | 24 | 48 | 96 | … | ∞ |
|---|---|---|---|---|---|---|---|
| Chance of one face | 1/6 | 1/12 | 1/24 | 1/48 | 1/96 | … | **0** |

> "When we're talking about continuous variables which have infinite possible values, we can't talk about any one specific value because they always end up with a probability of zero. So we have to talk about ranges." (00:01:31–00:01:41)

Slide 33: probabilities are defined on **intervals** such as $P(53.5\le X\le54.5)$, $P(X<54)$ or $P(X\ge53)$, never $P(X=54)$.

## Part 2 — The probability density function (00:01:46–00:05:20)

**Plain words:** the *PDF* (here a *probability density function*, written $f(x)$) is a curve. The probability of landing between two values is **the area under the curve between them**.

Slide 35 example: a car's speed is somewhere between 60 and 90 mph, with the curve bell-shaped around 75.

```text
 f(x)         ____
             /    \         P(70 ≤ X ≤ 75) = shaded area
            /▓▓▓▓  \
       ____/▓▓▓▓▓▓  \____
      60   70   75    90   mph
```

| Rule for $f(x)$ | Why |
|---|---|
| Can't be negative | area can't be negative |
| **Total area under the curve = 1** | something in the range has to happen (00:03:21) |
| Height **can be bigger than 1** | only the *area* has to be at most 1 (00:03:34) |

> "These do not correspond to probabilities. The y axis is called $f(x)$. These are called probability densities." (00:02:35)

The **golf-ball example** later (slide 45) shows it: the diameters have standard deviation 0.01 mm, so the curve is very tall and narrow, with heights "in the forties" (00:12:41). That is fine, since the area is still 1.

**Less-than-or-equal vs less-than** (00:04:53–00:05:12): $P(a\le X\le b)$ and $P(a<X<b)$ are the same for a continuous variable, because a single point has zero area ("zero measure"). You will see both written.

**The CDF is the friendly one** (slide 36, 00:03:46–00:04:37): $F(x)=P(X\le x)$ is the area up to $x$. These *are* genuine probabilities. In the speed example $F(75)=0.5$ (half the area is to the left) and $F(90)=1$. It rises from 0 to 1 in an S-shape.

## Part 3 — Mean and variance: same idea, integral for sum (00:05:20–00:06:18)

Slide 38:

| | Discrete | Continuous |
|---|---|---|
| Mean | $E(X)=\sum x\,P(x)$ | $E(X)=\int x\,f(x)\,dx$ |
| Variance | $\sum (x-\mu)^2P(x)$ | $\int (x-\mu)^2f(x)\,dx$ |

An integral is the continuous version of a sum ("it's calculus; we're not going into any calculus in this module", 00:05:50). You integrate the **density** $f(x)$, not a probability. The slide's words: the mean is "the balancing point or fulcrum", the variance "a measure of dispersion about the mean". A balance, as in physics.

## Part 4 — The continuous uniform distribution (00:06:18–00:09:43)

Every value from $a$ to $b$ is equally "dense". The curve is a flat rectangle. For the total area to be 1, the **height must be** $\dfrac{1}{b-a}$ (width $\times$ height $=1$, 00:06:37).

| Property | Continuous uniform |
|---|---|
| Parameters | $a$ lower limit, $b$ upper limit |
| Density $f(x)$ | $\dfrac{1}{b-a}$ (a density, not a probability) |
| CDF $P(X\le x)$ | $\dfrac{x-a}{b-a}$ (a straight line) |
| Mean | $\dfrac{a+b}{2}$ |
| Standard deviation | $\sqrt{\dfrac{(b-a)^2}{12}}$ |
| Excel | `=a+(b-a)*RAND()` (returns 1 value); in R `runif(k,a,b)` |

> [!note] Not from the lecture
> Compare the **discrete** uniform in [[28 Discrete distributions]] Part 7: there $\frac{(b-a+1)^2-1}{12}$ and $\frac{1}{b-a+1}$. The "+1"s vanish here because the interval is a length, not a count.

Excel's `RAND()` gives 0 to 1 only, so scale it: multiply by $(b-a)$, then add $a$ (00:07:42–00:07:52).

**Slide 41, anaesthesia.** The time for a painkiller to work is uniform from 15 to 30 minutes, written $X\sim U(15,30)$:

$$\mu=\frac{15+30}{2}=22.5\text{ min}\qquad \sigma=\sqrt{\frac{(30-15)^2}{12}}=4.33\text{ min}$$

**A probability from a uniform** (00:09:02–00:09:43): it is a length divided by the total length.

$$P(20\le X\le25)=\frac{25-20}{30-15}=\frac{5}{15}=\frac13$$

Check by eye: the flat rectangle's 5-minute slice is a third of its width.

## Part 5 — The normal distribution (00:09:43–00:12:08)

The bell curve, also called the *Gaussian*. Slides 43–44.

| Property | Normal $N(\mu,\sigma)$ |
|---|---|
| Parameters | $\mu$ = mean (where the peak is), $\sigma$ = standard deviation (the width) |
| Domain | $-\infty<X<+\infty$ |
| Shape | symmetric, bell-shaped, one peak |
| Within $\mu\pm3\sigma$ | about **99.7%** of the area |
| Excel | `=NORM.DIST(x, μ, σ, 0)` for the density, `…,1)` for the CDF |

Density formula (slide 44): $f(x)=\dfrac{1}{\sigma\sqrt{2\pi}}\,e^{-\frac12\left(\frac{x-\mu}{\sigma}\right)^2}$. The lecturer reads it out but doesn't use it by hand (00:11:02–00:11:22).

> [!note] Audio slip
> The slide's parameter table writes $\alpha$ for the standard deviation and the captions say "a mean and a standard deviation… alpha". It means $\sigma$.

The word *mesokurtic* on the slide is about "how thick the tails are", which the lecturer says is "slightly outside of the domain of this talk" (00:11:37–00:12:03).

## Part 6 — All normals are the same shape (00:12:08–00:15:37)

Slide 45 compares golf-ball diameters ($\mu=42.70$ mm, $\sigma=0.01$ mm) with exam scores ($\mu=70$, $\sigma=10$).

- **Change $\mu$:** the curve **slides** along the axis; "add ten to a mean, it just adds ten to all the values, but it's still the same shape" (00:13:33–00:13:47).
- **Change $\sigma$:** the curve **stretches or squashes** along the axis (00:13:47–00:14:04).

So any normal can be turned into the **standard normal**, with mean 0 and standard deviation 1 (slide 47). This is the Z-normalisation from week 1 ([[21 Numerical summaries]] Part 10):

$$z=\frac{x-\mu}{\sigma}$$

*What it asks:* "how many standard deviations is $x$ from the mean?" Plan: standardise → compute → transform back (00:14:35–00:14:43). The standard normal's density is simply $f(z)=\frac{1}{\sqrt{2\pi}}e^{-z^2/2}$. Excel: `=NORM.S.DIST(z,1)`.

> "There is no simple formula for normal areas so we need tables or Excel." (slide 47)

## Part 7 — Reading the table (00:15:37–00:18:46)

The course text's **Appendix C-1** gives the area under the standard normal **from 0 up to $z$** (slide 49). Appendix C-2 gives the **cumulative** area (from $-\infty$ up to $z$).

**Pencil-and-paper method (C-1), from slide 49** (00:15:59–00:16:37). To find $P(0<Z<1.96)$:

1. Split $1.96$ into $1.9$ and $0.06$.
2. Go down the **rows** to $1.9$.
3. Go across the **columns** to $0.06$.
4. Where they meet is the area.

Excerpt around that cell (the layout is the book's; the numbers are generated by me and match the slide's .4750):

```text
        .04     .05     .06     .07        ← column: second decimal
 1.9   .4738   .4744   .4750   .4756
 ↑ row: first decimal
                        ▲
              P(0 < Z < 1.96) = .4750
```

**Then use symmetry** (slide 51, 00:16:42–00:17:18). The curve is symmetric, so half the area (0.5000) is to the right of 0:

| You want | Working | Answer |
|---|---|---|
| $P(0<Z<1.96)$ | read the table | $0.4750$ |
| $P(Z>1.96)$ (right tail) | $0.5000-0.4750$ | $0.0250$ |
| $P(-1.96<Z<1.96)$ (centre) | $2\times0.4750$ | $0.9500$ |

So **±1.96 standard deviations holds 95%** of a normal distribution.

> [!note] Audio slip
> At 00:17:32 the lecturer starts "one standard deviation… no, that's not right" and corrects himself: the 95% belongs to ±1.96, not one standard deviation.

The usual rule of thumb (00:17:46–00:18:09):

| Distance from the mean | Share of the area |
|---|---|
| ±1 standard deviation | about 68% |
| ±2 standard deviations (really ±1.96) | about 95% |
| ±3 standard deviations | about 99.7% |

Points beyond ±3 are "candidates for outliers", but the normal isn't cut off there: it goes on to $\pm\infty$ (00:18:00–00:18:16).

## Part 8 — From an area back to a z (00:18:46–00:19:47)

**Slide 55: what $z$ marks the top 1%?** Only 1% should lie to the right of $z$. The table starts at 0, so the area from 0 to $z$ is $0.5000-0.0100=0.4900$. Look for $0.4900$ **inside** the table and read back the row and column: $z=2.33$.

Other common ones (00:19:25–00:19:47): the top 25% starts at $z=0.675$, and the middle 50% lies between $\pm0.675$.

## Part 9 — Worked examples (00:19:47–00:21:37)

**John's exam (slide 57).** $X\sim N(75,\,7)$. Find $P(X<86)$.

| Step | Working | Result |
|---|---|---|
| 1. Standardise | $z=\dfrac{86-75}{7}=\dfrac{11}{7}$ | $1.57$ |
| 2. Meaning | his score is 1.57 standard deviations above the mean | |
| 3. Area to the left | C-2 gives $P(Z<1.57)$ directly. Or C-1 area $0.4418$ **plus the left half** $0.5000$ | $0.9418$ |

"John is approximately in the 94th percentile": better than 94% of the class (00:20:13–00:20:31).

**At least 65 (slide 58).** Same exam. $P(X\ge65)$.

| Step | Working | Result |
|---|---|---|
| 1. Standardise | $z=\dfrac{65-75}{7}$ | $-1.43$ |
| 2a. Table C-1 | $P(-1.43<Z<0)=0.4236$, add the right half $0.5000$ | $0.9236$ |
| 2b. Table C-2 | $1-P(Z<-1.43)=1-0.0764$ | $0.9236$ |

Both ways give **92.4%**. Method 2b "starts from minus infinity upwards and makes a slightly easier computation" (00:21:06).

**Check with a number:** 65 is *below* the mean 75, so "at least 65" should be *more* than half. $0.9236>0.5$ ✓.

## Part 10 — From a z back to a score: the inverse (00:21:37–00:22:36)

Undo the standardising, in reverse order (slide 60, 00:21:46–00:22:06):

$$z=\frac{x-\mu}{\sigma}\quad\Longrightarrow\quad x=\mu+z\,\sigma$$

"Multiply by the standard deviation, then add the mean." For the exam ($\mu=75,\ \sigma=7$):

| Percentile | $z$ | $x=75+z\times7$ | Rounded |
|---|---|---|---|
| 95th (top 5%) | 1.645 | 86.52 | 87 |
| 90th (top 10%) | 1.282 | 83.97 | 84 |
| 75th (top 25%) | 0.675 | 79.73 | 80 |
| 25th (bottom 25%) | −0.675 | 70.28 | 70 |
| 10th (bottom 10%) | −1.282 | 66.03 | 66 |
| 5th (bottom 5%) | −1.645 | 63.49 | 63 |

The lecturer calls "the 90th percentile… 1.645" at 00:22:06, which is the 95th on the slide (1.282 is the 90th).

> [!warning] Common slips
> - **Asking for $P(X=\text{one value})$.** For a continuous variable that is 0. Ask for an interval.
> - **Reading the density as a probability.** A height of 40 is fine; probabilities are areas.
> - **Forgetting the 0.5000** when using C-1: the table's area runs from 0 to $z$, not from the left end.
> - **Wrong side of the mean.** For $z=-1.43$, the table area from 0 is the same as for $+1.43$ (symmetry), but the question decides whether to add or subtract 0.5. Always sketch the bell and shade.
> - **Dividing by the variance or by $\sigma^2$** instead of $\sigma$ when standardising.
> - **Using the discrete uniform's "+1"** for a continuous uniform.
> - **Mixing up the two tables.** C-1 = from 0 to $z$; C-2 = from the far left to $z$.

## Practice

> [!note] Not from the lecture
> New revision questions using the lecture's ideas. All answers were checked in Python. Use four decimal places and the course-text tables or Excel.

**1. Why can't we ask for $P(X=75)$ for a car's speed?**

> [!success]- Answer
> A continuous variable has infinitely many possible values, so any one exact value has probability 0. Ask for an interval like $70\le X\le75$.

**2. The density at $x=40$ is 43. Is that a mistake?**

> [!success]- Answer
> No. A density can be larger than 1. The *area* under the whole curve must be 1, and with a tiny spread (like the golf balls' 0.01 mm) the curve is tall and narrow.

**3. $X\sim U(0,10)$ minutes. What is the height of the density, and $P(2\le X\le5)$?**

> [!success]- Answer
> Height $\frac{1}{10-0}=0.1$. $P=\frac{5-2}{10}=0.3$.

**4. $X\sim U(10,20)$. Find the mean and standard deviation.**

> [!success]- Answer
> Mean $=\frac{10+20}{2}=15$. $\sigma=\sqrt{\frac{(20-10)^2}{12}}=\sqrt{8.33}\approx2.89$.

**5. $P(Z>1.96)$ and $P(-1.96<Z<1.96)$?**

> [!success]- Answer
> $0.5000-0.4750=0.0250$; and $2\times0.4750=0.9500$.

**6. Scores are $N(70,10)$. Find the z-score of 85 and $P(X<85)$.**

> [!success]- Answer
> $z=\frac{85-70}{10}=1.5$. $P(Z<1.5)=0.9332$ (table area 0 to 1.5 is $0.4332$, plus $0.5000$).

**7. Find $P(Z\ge-1)$.**

> [!success]- Answer
> $0.3413+0.5000=0.8413$. The area from $-1$ to 0 equals the area from 0 to 1 by symmetry; then add the whole right half.

**8. Scores are $N(70,10)$. What score marks the 90th percentile?**

> [!success]- Answer
> $x=\mu+z\sigma=70+1.282\times10=82.82$. About 83.

**9. Spot the slip: "$P(Z<1.57)=0.4418$, since the table says so."**

> [!success]- Answer
> The C-1 table gives the area from 0 to 1.57, which is $0.4418$. For "less than 1.57" you must add the left half: $0.4418+0.5000=0.9418$.

**10. Scores are $N(50,5)$. A student scores 40. Find $P(X<40)$ and say what it means.**

> [!success]- Answer
> $z=\frac{40-50}{5}=-2$. $P(Z<-2)=0.0228$. About 2.3% of students score lower, so 40 is two standard deviations below the mean.

**11. Explain in one sentence what happens to a normal curve if you raise the mean by 10, keeping $\sigma$ the same.**

> [!success]- Answer
> The whole curve slides 10 units to the right; the shape and width are unchanged.

**12. Scores are $N(70,10)$. What proportion score between 60 and 80?**

> [!success]- Answer
> $z=\pm1$, so the area is $2\times0.3413=0.6826$, about 68% (the "±1 standard deviation" rule).

## Next

[[30 Sampling and estimation]]. Earlier: [[28 Discrete distributions]]; the z-normalisation first appeared in [[21 Numerical summaries]].
