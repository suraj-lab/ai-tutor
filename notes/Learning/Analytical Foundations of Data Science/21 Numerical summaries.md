---
topic: Analytical Foundations of Data Science (BUCI091H7), Week 6 Statistics 1.3, centre, spread, quartiles, correlation, shape
lecture: "lectures/BUCI091H7/Stats 1.3_default.txt"
status: notes written, not yet taught or practised
---
# Numerical summaries

**The question:** how do you describe a whole column of numbers with a few numbers: where is the middle, how spread out is it, how lopsided is it, and how do two columns move together?
**The answer:** pick a measure of **centre** (mean, median, mode …), a measure of **spread** (range, standard deviation, quartiles …), a measure of **shape** (skewness) and, for two variables, a measure of **linear association** (correlation). Each measure has a weakness, usually to outliers, so you choose by what you need.

> [!tip] The one idea
> **The mean is the balance point; the median is the middle rank.** Move one extreme value and the mean shoots after it, because it is the point where the data balances like a lever. The median only counts how many values are on each side, so it does not move. Almost every later choice (standard deviation or quartiles, mean or trimmed mean) is the same trade: *sensitive to extremes* versus *robust to extremes*.

Video length 39:57. Timestamps are `hh:mm:ss` in `Stats 1.3_default.txt`. Formulas and tables were read from the slides in the video (slide numbers 4-70 to 4-123). Follows [[20 Describing data visually]]. The lesson plan is [[22 Statistics teaching prep]].

> [!note] Not from the lecture
> Everything labelled "check" was recomputed in Python from the 33 car-brand values on slide 4-70. Standard deviation, variance, the coefficient of variation, skewness and kurtosis of the car data are **mine** (the lecture shows the formulas but not these results). Slide slips are listed at the end.

## The running example: defects per 100 vehicles (slide 4-70)

J.D. Power 2010 initial quality study: defects per 100 vehicles for 33 brands. Reported rates "are based on a sample of vehicles within each brand".

| Brand | Defects | Brand | Defects | Brand | Defects |
|---|---|---|---|---|---|
| Acura | 86 | Hyundai | 102 | MINI | 133 |
| Audi | 111 | Infiniti | 107 | Mitsubishi | 146 |
| BMW | 113 | Jaguar | 130 | Nissan | 111 |
| Buick | 114 | Jeep | 129 | Porsche | 83 |
| Cadillac | 111 | Kia | 126 | Ram | 110 |
| Chevrolet | 111 | Land Rover | 170 | Scion | 114 |
| Chrysler | 122 | Lexus | 88 | Subaru | 121 |
| Dodge | 130 | Lincoln | 106 | Suzuki | 122 |
| Ford | 93 | Mazda | 114 | Toyota | 117 |
| GMC | 126 | Mercedes-Benz | 87 | Volkswagen | 135 |
| Honda | 95 | Mercury | 113 | Volvo | 109 |

Sorted: 83, 86, 87, 88, 93, 95, 102, 106, 107, 109, 110, 111, 111, 111, 111, 113, 113, 114, 114, 114, 117, 121, 122, 122, 126, 126, 129, 130, 130, 133, 135, 146, 170. So $n = 33$, smallest 83 (Porsche, best), largest 170 (Land Rover, worst).

## Part 1 — Reading the data (00:00:03–00:02:50)

"Audi has 111 defects per 100 vehicles. That's more than one defect per vehicle." Dividing by 100 vehicles makes brands comparable: "the number of vehicles on the road doesn't matter."

**The defect rate is continuous**, not a count: 4 defects in 3 vehicles is a rate of $4/3 = 1.33$ per vehicle, which no raw count could be. The dot plot shows a dense middle and "some bigger outliers on the sides"; the histogram shows a **right skew** (note 20, Part 5).

## Part 2 — The mean (00:02:45–00:05:06)

$$\bar{x} = \frac{\sum_{i=1}^{n} x_i}{n}\ \text{(sample)} \qquad \mu = \frac{\sum_{i=1}^{N} x_i}{N}\ \text{(population)}$$

Add all the values, divide by how many there are. Read $\sum_{i=1}^{n} x_i$ as "add up $x_1, x_2, \dots, x_n$".

| | Population | Sample |
|---|---|---|
| Size | $N$ (every case) | $n$ (the ones you measured) |
| Mean | $\mu$ | $\bar{x}$ |
| Idea | the true value | an **estimate** of the true value |

> "In general we'd never have that data. We only have a sample … that little n is going to be much smaller than big N." (00:03:36)

So $\bar{x}$ "is an estimate of this thing" $\mu$. Inference (weeks 8-9) is about how good that estimate is.

**Worked example (cars):** the 33 values sum to 3785, so $\bar{x} = 3785/33 = 114.70$ (slide 4-86).

**Why the mean is a balance point.** Picture the dots of the plot as equal weights on a bar, with the fulcrum at the mean: the bar would balance there. Move one dot further out and the whole thing tips, so the mean must move. "The mean is very sensitive to outliers. If we make this a million, for example, the mean would just shoot up."

**Check with a number (mine):** replace the Land Rover's 170 with 1700. The sum rises by 1530, so the mean becomes $(3785 + 1530)/33 = 161.06$. One value shifted the mean from 114.70 to 161.06.

## Part 3 — Median and mode (00:05:06–00:07:50)

**Median:** sort the data and take the middle. "You have 50% below, 50% above" (the 50th percentile).

| Number of values | Where the median is | Example | Median |
|---|---|---|---|
| Odd (3, 5, 9) | the middle value, exactly | 3, 5, 9 | 5 |
| Even (3, 5, 8, 20) | between the two middle values: add them, divide by 2 | $(5 + 8)/2$ | 6.5 |

It is **robust**: it depends only on rank. "You replace [the top value] with a huge number, it doesn't matter. It won't affect the actual value of the median."

**Mode:** "just the most frequent value." Cars: 111 (four brands share it: Audi, Cadillac, Chevrolet, Nissan). Two warnings:

- There can be **more than one** mode (bimodal, multimodal).
- There can be none: "if every single value is unique … either everything is a mode or none of them."
- The lecturer's example has two modes. Mine: 10, 10, 11, 12, 13, 13 has modes 10 and 13.

**Check with a number (mine):** data 3, 5, 6, 8, 9: mean 6.2, median 6. Replace 9 by 90: mean $= 112/5 = 22.4$, median still 6.

## Part 4 — How mean, median and mode move with skew (00:07:15–00:08:00)

```mermaid
flowchart LR
    subgraph sym["Symmetric"]
      S["mean = median = mode"]
    end
    subgraph right["Skewed right (tail right)"]
      R["mode  <  median  <  mean<br/>mean is dragged furthest into the tail"]
    end
    subgraph left["Skewed left (tail left)"]
      L["mean  <  median  <  mode"]
    end
```

> "The mean starts to move a lot faster than anything else because it gets more affected by these larger values … The median is far more robust." (00:07:30)

This is for a single-peaked shape. **Cars:** mode 111 < median 113 < mean 114.70, matching the right skew.

## Part 5 — Geometric mean and growth rates (00:08:00–00:10:15)

**Geometric mean:** multiply the values, then take the $n$-th root.

$$GM = \sqrt[n]{x_1 \times x_2 \times \dots \times x_n}$$

For 2, 3, 7: $\sqrt[3]{2 \times 3 \times 7} = \sqrt[3]{42} = 3.476$. Use it "when things are being multiplied", for compound growth. Taking logs turns the product into a sum; the lecturer skips that.

**Average growth rate** (slide 4-83, JetBlue Airways revenue): each year's ratio is that year's revenue over the previous year's.

| Year | Revenue | Ratio to previous year |
|---|---|---|
| 2011 | 4,504 | |
| 2012 | 4,982 | $4982/4504 = 1.1061$ |
| 2013 | 5,441 | $5441/4982 = 1.0921$ |
| 2014 | 5,817 | $5817/5441 = 1.0691$ |
| 2015 | 6,416 | $6416/5817 = 1.1030$ |

The geometric mean of the four ratios multiplies them, and the middles **cancel** (every numerator cancels the next denominator), leaving first and last:

$$GR = \sqrt[n-1]{\frac{x_n}{x_1}} - 1 = \sqrt[4]{\frac{6416}{4504}} - 1 = 1.09248 - 1 = 0.0925 \approx \mathbf{9.2\%\ per\ year}$$

"$n - 1$" because five years give four growth steps ("pairs of values, always one less").

**Check with a number (mine):** $4504 \times 1.09248^4 = 6415.8 \approx 6416$ ✓. Growing 9.2% four times lands exactly on the final revenue; that is what the geometric mean is for.

**Why not the ordinary mean of growth rates?** Mine: revenue 100 → 150 → 150 has ratios 1.5 and 1.0. The ordinary mean growth is $25\%$, but $100 \times 1.25 \times 1.25 = 156.25$, not 150. The geometric mean growth is $\sqrt{1.5} - 1 = 22.5\%$, and $100 \times 1.2247 \times 1.2247 = 150$ ✓.

## Part 6 — Midrange, trimmed mean, summary of centres (00:10:20–00:12:05)

- **Midrange** $= (x_{min} + x_{max})/2$. "Very simple, very intuitive," but "very sensitive": one huge value moves it.
- **Trimmed mean:** drop a fraction of the smallest and the largest values, then take the ordinary mean of the rest, "the best of both worlds". The question is rounding: with 33 values you must trim a whole number of values. Software asks you how much to trim.

Slide 4-86 (Excel's measures of centre for the cars):

| Measure | Excel | Value |
|---|---|---|
| Mean | `=AVERAGE(Data)` | **114.70** |
| Median | `=MEDIAN(Data)` | **113** |
| Mode | `=MODE.SNGL(Data)` | **111** |
| Geometric mean | `=GEOMEAN(Data)` | **113.35** |
| Midrange | `=(MIN(Data)+MAX(Data))/2` | **126.5** |
| 5% trimmed mean | `=TRIMMEAN(Data,0.10)` | **113.94** |

Midrange: $(83 + 170)/2 = 126.5$, well above the others because 170 drags it. Trimmed mean: Excel's `0.10` means 10% in total, 5% from each end; 10% of 33 is 3.3, which rounds down to 2 values, one from each end. Drop 83 and 170, the mean of the other 31 is $3532/31 = 113.94$ ✓ (check).

> "Which one do you want to use? Up to you really, and what you're actually trying to achieve." (00:12:03)

| Sensitive to extreme values | Robust to extreme values |
|---|---|
| mean, midrange, range, variance | median, mode, trimmed mean, quartiles, IQR |

## Part 7 — Spread, and the range (00:12:05–00:13:55)

Three distributions can have the **same mean** (the lecturer's figure: all centred on 4) but very different **spread**: concentrated, more dispersed, very dispersed. The mean says nothing about that.

**Range** $= x_{max} - x_{min}$. Cars: $170 - 83 = 87$. Used already to choose histogram bins. Weakness: it depends on just **two** points, so one outlier changes it. "It is usually better to make the statistic dependent on more data."

## Part 8 — Variance, standard deviation, coefficient of variation (00:13:55–00:18:30)

**Sample variance** (slide 4-90):

$$s^2 = \frac{\sum_{i=1}^{n}(x_i - \bar{x})^2}{n - 1} \qquad \text{population: } \sigma^2 = \frac{\sum_{i=1}^{N}(x_i - \mu)^2}{N}$$

One operation at a time:

1. Find the mean $\bar{x}$.
2. For each value, find how far it is from the mean: $x_i - \bar{x}$.
3. Square each distance.
4. Add the squares.
5. Divide by $n - 1$.

**Why square?** "If the value is less than the mean we get negative, more than the mean positive. If we start to add those, they could cancel each other out. The square makes sure everything is positive, so everything contributes. The further away, the bigger the number."

**Worked example (mine, whole numbers):** data 5, 7, 9.

| $x_i$ | $x_i - \bar{x}$ (mean 7) | $(x_i - \bar{x})^2$ |
|---|---|---|
| 5 | −2 | 4 |
| 7 | 0 | 0 |
| 9 | 2 | 4 |
| | sum = 0 | sum = 8 |

$s^2 = 8/(3-1) = 4$. The plain deviations sum to 0 (that is the cancellation); the squares do not.

**Why $n - 1$?** The lecturer: it is "a scale factor … to do with degrees of freedom, with the fact that we've estimated $\bar{x}$, but we won't discuss that." It makes the estimate **unbiased**: "if you replace it just with $n$, it probably won't make a difference if $n$ is very large", but for small samples use $n - 1$. Cars: $s^2 = 10445.0/32 = 326.4$ (mine).

> [!note] Not from the lecture
> A one-line reason for $n-1$: the deviations are measured from $\bar{x}$, which is the point that makes them smallest, so dividing the sum by $n$ would come out a little too small on average. $n - 1$ corrects that.

**Standard deviation:** $s = \sqrt{s^2}$. The variance is in **squared** units ("miles squared … not a particularly useful thing"). The square root brings it back to miles: "a real distance". Because it is in the same units as the data, "you can put the mean and deviation on the same graph". Cars: $s = \sqrt{326.4} = 18.07$ defects per 100 vehicles. For 5, 7, 9: $s = \sqrt{4} = 2$.

**Coefficient of variation (CV), slide 4-92:**

$$CV = \frac{100 \times s}{\bar{x}}$$

Problem: measure distances from London in miles or in kilometres and you get a different spread. Divide by the mean and the units cancel, so you get "the same idea of spread" in either unit, and you can compare datasets with different units or different means. It is the standard deviation as a percent of the mean. It can exceed 100% in skewed data with outliers.

**Check with a number (mine):** lengths 10, 20, 30, 40 miles: $s = 12.91$, mean 25, $CV = 51.6\%$. In kilometres (× 1.609): $s = 20.78$, mean 40.2, $CV = 51.6\%$. $s$ changed, CV did not. Cars: $CV = 100 \times 18.07/114.70 = 15.75\%$.

**Absolute value instead of squares?** You can use $\lvert x_i - \bar{x} \rvert$, but "it's not differentiable" at 0, and calculus is how we find best fits later (optimisation). Squaring "is easy and you can differentiate".

## Part 9 — The 2-standard-deviation rule: Chebyshev and Gaussian (00:18:30–00:21:15)

Once you know $\bar{x}$ and $s$, you know something about how much data lies in an interval, whatever the shape.

**Chebyshev's theorem (slide 4-94):** at least $100\,[1 - 1/k^2]\%$ of values lie within $k$ standard deviations of the mean.

| $k$ | Within $\mu \pm k\sigma$, at least | If the data is Gaussian (bell-shaped) |
|---|---|---|
| 1 | (no guarantee) | 68% |
| 2 | $1 - 1/4 = $ **75%** | **95.4%** (the lecturer says 95.44) |
| 3 | $1 - 1/9 = $ 88.9% (the slide prints "88.0%") | **99.73%** |
| 4 | $1 - 1/16 = $ 93.8% | |

"Although applicable to any data set, these limits tend to be rather wide." Gaussians come in two weeks (week 8).

**Worked example (the lecturer's):** 80 students, exam scores roughly Gaussian. Within 2 standard deviations: $0.9544 \times 80 = 76.35 \to$ **76 students**. So 4 are outside: 2 below and 2 above. This holds "whatever the mean is". The lecturer notes exam results often are not Gaussian (they are often bimodal).

**Cars (my check):** $\bar{x} \pm 2s = 114.70 \pm 36.13$, i.e. 78.6 to 150.8. 32 of the 33 brands lie inside (all but the Land Rover's 170). That is 97%, above Chebyshev's 75%.

## Part 10 — Standardising (00:21:16–00:22:05)

Subtract the mean from every value: the new mean is **0**. Then divide by the standard deviation: the new standard deviation is **1**. "A way in which you can standardise data to be used in other systems": some programs require data on a known scale, "you're not going to give it anything which is very large or very small". The result for each value, $z = (x - \bar{x})/s$, is how many standard deviations it sits from the mean.

**Check with a number:** exam mean 70, $s = 5$, a score of 85: $z = (85 - 70)/5 = 3$. Cars: Land Rover has $z = (170 - 114.70)/18.07 = 3.06$, Porsche $z = -1.75$.

## Part 11 — Outliers (00:22:05–00:24:50)

Slide 4-98 (the lecturer: "slightly ad hoc definitions"):

| Label | Rule |
|---|---|
| **Unusual** | more than 2 standard deviations from the mean |
| **Outlier** | more than 3 standard deviations from the mean |

Lines to investigate, not to delete: "any values which are three or maybe four standard deviations away, they're looking a little bit odd. You should be investigating further." A single standard deviation out "is not going to be an issue". For large samples (say $n = 1000$) a few values beyond 3 standard deviations are no surprise; for small samples (under about 30) the comparison with a normal curve "may be risky".

**Cars:** limits $114.70 \pm 3 \times 18.07$ = 60.5 to 168.9. The Land Rover's 170 is just outside, and is the only value beyond 2 standard deviations too.

**The "range ÷ 6" shortcut** (00:23:35): if the whole range $x_{max} - x_{min}$ spans about $\pm 3$ standard deviations, then $s \approx \text{range}/6$. Lecturer: "a very crude estimate … not a great thing. I don't really recommend doing this." Cars: $87/6 = 14.5$, against the true 18.07.

## Part 12 — Percentiles and quartiles (00:25:00–00:28:20)

- **Percentile:** sort the data, cut into 100 equal groups. Cutting into ten groups (deciles; the transcript says "quintile", which is five groups, so a slip) or four groups (**quartiles**) works the same way.
- A percentile usually does not land on a single item, so you **interpolate** (slide 4-101). Example: 95th percentile of $n = 73$ items. $0.95 \times 73 = 69.35$, so go 0.35 of the way from the 69th value to the 70th: $x_{69} + 0.35\,(x_{70} - x_{69})$. It is "exactly how we did with the median", a generalisation.
- **Quartiles** (four groups) $Q_1, Q_2, Q_3$ ("there've got to be three values"): $Q_1$ = 25% point, $Q_2$ = the median (50%), $Q_3$ = 75% point. They "are meaningful even for fairly small samples".
- **Interquartile range:** $IQR = Q_3 - Q_1$, the span of the middle 50% of the data.
- **How to find them:** "a median of a median". Split at the median. $Q_1$ is the median of the lower half. $Q_3$ is the median of the upper half.

**Worked example (mine):** 1, 3, 5, 7, 9, 11, 13, 15 (eight values).

| Step | Result |
|---|---|
| Median (between 7 and 9) | $(7 + 9)/2 = 8$ |
| Lower half: 1, 3, 5, 7 | $Q_1 = (3 + 5)/2 = 4$ |
| Upper half: 9, 11, 13, 15 | $Q_3 = (11 + 13)/2 = 12$ |
| IQR | $12 - 4 = 8$ |

**Cars (slide 4-110):** $Q_1 = 107$, $Q_2 = 113$, $Q_3 = 126$, so $IQR = 19$.

> [!note] Not from the lecture
> For 33 values the slide's 107 comes from taking the lower half as the first 17 values (the median included). Leaving the median out gives $Q_1 = 106.5$. Different books and packages differ slightly; $Q_3 = 126$ either way.

## Part 13 — Box plots, fences and the midhinge (00:28:20–00:31:55)

**Five-number summary:** minimum, $Q_1$, median, $Q_3$, maximum. A **box plot** draws a box from $Q_1$ to $Q_3$ with a line at the median, and a whisker out to each end.

```text
   min        Q1      median     Q3             max
    |---------[:::::::|::::::::::]--------------|
              <- middle 50% (IQR) ->
```

The median need not be centred in the box. "If it's skewed left, the box moves to the right"; the uniform case has a much wider box. Each whisker plus box shows where the centre and spread are.

**Fences (slide 4-110), to flag unusual points:**

| | Lower | Upper |
|---|---|---|
| Inner fence | $Q_1 - 1.5\,(IQR)$ | $Q_3 + 1.5\,(IQR)$ |
| Outer fence | $Q_1 - 3.0\,(IQR)$ | $Q_3 + 3.0\,(IQR)$ |

Beyond an inner fence is an **outlier**; beyond an outer fence an **extreme outlier**. **Cars** ($Q_1 = 107$, $Q_3 = 126$, $IQR = 19$):

| | Lower | Upper |
|---|---|---|
| Inner | $107 - 1.5(19) = 78.5$ | $126 + 1.5(19) = 154.5$ |
| Outer | $107 - 3(19) = 50$ | $126 + 3(19) = 183$ |

The Land Rover's 170 is above 154.5 (an outlier) but below 183 (not extreme). No brand is below 78.5. This agrees with the 3-standard-deviation rule, but uses only quartiles, so it is **not distorted by the outlier it is looking for**.

> "Relying on these techniques to automatically remove outliers is probably not a good idea. It's just a good way of allowing you to view data points which probably need to be investigated further." (00:31:20)

**Midhinge** $= (Q_1 + Q_3)/2$, an average of the quartiles, "not influenced by outliers". It is always exactly halfway between $Q_1$ and $Q_3$, but the median can sit anywhere in the box, so comparing them describes skew:

| Median vs midhinge | Shape |
|---|---|
| median < midhinge | skewed right (longer right tail) |
| median ≈ midhinge | symmetric |
| median > midhinge | skewed left (longer left tail) |

**Cars:** midhinge $= (107 + 126)/2 = 116.5 >$ median 113, so the median is below the midhinge: skewed right ✓.

## Part 14 — Two variables: covariance and correlation (00:32:00–00:35:20)

**Covariance** (slide 4-113): for each observation $(x_i, y_i)$ multiply how far $x$ is from its mean by how far $y$ is from its mean, then add.

$$s_{xy} = \frac{\sum_{i=1}^{n}(x_i - \bar{x})(y_i - \bar{y})}{n - 1} \qquad \text{(population: divide by } N\text{, with } \mu_x, \mu_y\text{)}$$

Sign: if big $x$ goes with big $y$ both factors are positive; if big $x$ goes with small $y$ the product is negative. A positive sum means they rise together. The units are unpredictable ($x$-units times $y$-units), "so analysts generally work with the correlation coefficient".

**Sample correlation coefficient $r$** (slide 4-115): divide by the two standard deviations.

$$r = \frac{\sum (x_i - \bar{x})(y_i - \bar{y})}{\sqrt{\sum (x_i - \bar{x})^2}\ \sqrt{\sum (y_i - \bar{y})^2}} = \frac{s_{xy}}{s_x\, s_y}$$

| $r$ | Meaning |
|---|---|
| near $+1$ | strong positive linear relationship |
| near $-1$ | strong negative linear relationship |
| near $0$ | little or no **linear** relationship |

Always between $-1$ and $+1$. It "is more related to a standardised version" of the covariance.

**It only measures straight-line relationships.** "If you have data which is not linear … it's not going to work. It has to be linear correlations for these things to work." Plot first (note 20, Part 8).

**Worked example (mine, whole numbers):** pairs $(1,1), (2,3), (3,2), (4,4)$. $\bar{x} = 2.5$, $\bar{y} = 2.5$.

| $x_i$ | $y_i$ | $x_i - \bar{x}$ | $y_i - \bar{y}$ | product | $(x_i-\bar{x})^2$ | $(y_i-\bar{y})^2$ |
|---|---|---|---|---|---|---|
| 1 | 1 | −1.5 | −1.5 | 2.25 | 2.25 | 2.25 |
| 2 | 3 | −0.5 | 0.5 | −0.25 | 0.25 | 0.25 |
| 3 | 2 | 0.5 | −0.5 | −0.25 | 0.25 | 0.25 |
| 4 | 4 | 1.5 | 1.5 | 2.25 | 2.25 | 2.25 |
| | | | sum | **4** | **5** | **5** |

$r = 4/(\sqrt{5} \times \sqrt{5}) = 4/5 = 0.8$: a fairly strong positive linear relationship.

## Part 15 — Weighted mean and grouped mean (00:35:20–00:37:40)

**Weighted mean (slide 4-117).** Give each value a weight $w_j$, a fraction of the total, with **weights summing to 1**:

$$\bar{x} = \sum_{j=1}^{k} w_j x_j, \qquad \sum_j w_j = 1$$

Weights: homework 30%, midterm 20%, final 40%, project 10%. Scores 85, 68, 78, 90.

| Item | Weight | Score | Weight × score |
|---|---|---|---|
| Homework | 0.30 | 85 | 25.5 |
| Midterm | 0.20 | 68 | 13.6 |
| Final | 0.40 | 78 | 31.2 |
| Project | 0.10 | 90 | 9.0 |
| | 1.00 | | **79.3** |

The slide says 79.3 (the lecturer says "79"). The plain mean of the four scores would be 80.25, which ignores that the final counts for more. "It is crucial that these weights add up to one."

**Grouped mean (slide 4-118).** If data are already grouped, the "weight" is the frequency. Instead of $10 + 10 + 10 + 8 + 8 + 8 + 8$ divided by 7, write $(3 \times 10 + 4 \times 8)/7 = 62/7 = 8.86$. For grouped intervals use each interval's midpoint $m_j$ with its frequency $f_j$:

$$\bar{x} = \frac{\sum_{j=1}^{k} f_j m_j}{n}, \qquad n = \sum_j f_j$$

**Check with the P/E table (mine):** bins 0-10 … 50-60 with midpoints 5, 15, … 55 and frequencies 2, 24, 11, 4, 1, 2: $(10 + 360 + 275 + 140 + 45 + 110)/44 = 940/44 = 21.36$. The true mean of the 44 values is 20.61. Grouping loses information, so it is an **estimate**.

## Part 16 — Skewness and kurtosis (00:37:40–00:39:46)

**Skewness coefficient** (slide 4-121, Excel's `=SKEW(Data)`):

$$\text{Skewness} = \frac{n}{(n-1)(n-2)} \sum_{i=1}^{n}\left(\frac{x_i - \bar{x}}{s}\right)^3$$

Cubing keeps the sign (a negative distance cubed is negative), unlike squaring. So:

| Skewness | Shape |
|---|---|
| less than 0 | skewed left (tail on the left) |
| about 0 | symmetric |
| greater than 0 | skewed right (tail on the right) |

"Cubing things often is not really useful if you've got all the noise in your data." Cars: skewness $= +0.63$ (mine), right-skewed ✓.

**Pearson 2 skewness (slide 4-123):** $Sk_2 = 3(\bar{x} - m)/s$ with $m$ the median. "The difference between the mean and median in terms of standard deviations." Same sign rule. Cars: $3(114.70 - 113)/18.07 = 0.28$, positive, so right-skewed.

**Kurtosis** tells you how heavy the **tails** are (thin tails versus fat ones that give more outliers). The lecturer gives no formula: "rather more complicated, which we won't need to go into". Mine, not from the lecture: the cars' excess kurtosis (Excel `KURT`) is $+1.64$, heavier tails than a bell curve, driven by the 170.

## Summary table

| Want | Use | Robust to outliers? |
|---|---|---|
| Centre | mean | no |
| Centre | median | yes |
| Centre | trimmed mean | mostly |
| Centre of growth ratios | geometric mean | no |
| Spread | range | no |
| Spread | standard deviation, variance | no |
| Spread | IQR | yes |
| Comparing spread across units | coefficient of variation | no |
| Shape | skewness, midhinge vs median | skewness no, midhinge yes |
| Two variables | correlation $r$ | no, and only for straight lines |

## Slips in the recording (flagged)

- **Chebyshev $k = 3$:** slide 4-94 prints "at least 88.0%". $1 - 1/9 = 0.889$, so **88.9%**. The lecturer says "88".
- **Growth rate:** the slide writes the last step as "$1.09248 - 1 = 0.92$"; it is $0.0925$, i.e. 9.2% (the bullet on the slide says 9.2%).
- **Gaussian 2 sd:** the lecturer says 95.44%; the exact value is 95.45%.
- **Trimmed mean:** the slide labels it "5% trim" but the Excel formula has `0.10`: Excel's argument is the *total* fraction trimmed (5% per end).
- **Quartile convention:** see the note under Part 12.
- **Transcript noise:** "variants" for variance, "tru mean" for trimmed mean, "ketosis" for kurtosis. I corrected these. The garbled sentence about the correlation range ("point five") means: weakly correlated values sit between 0 and ±1, near zero for no correlation.
- **Unconfirmed:** "Six Sigma" in Part 11 is the lecturer's name for the $\pm 3s$ (six-wide) range.

## Common slips

> [!warning] Common slips
> - **Using the mean when there are outliers.** Check the median, or trim.
> - **Even $n$, median:** forgetting to average the two middle values.
> - **Dividing by $n$ instead of $n - 1$** for a sample variance (the lecture's formula uses $n - 1$).
> - **Quoting variance as if it were in the data's units.** It is squared; take the root.
> - **Comparing standard deviations across different units or very different means.** Use the CV.
> - **Weights that do not sum to 1** in a weighted mean.
> - **Taking the plain mean of growth *rates*.** Use the geometric mean of the ratios.
> - **Reading $r = 0$ as "no relationship".** It means no *linear* one.
> - **Removing "outliers" automatically.** The fences tell you what to investigate.
> - **Reading skew from the body.** It is the tail (note 20).

## Practice

1. **Compute:** find the mean, median and mode of 2, 4, 4, 4, 5, 5, 7, 9.

> [!success]- Answer
> Sum 40, so mean $40/8 = 5$. Eight values, the middle two (4th and 5th) are 4 and 5, so median 4.5. Mode 4 (it appears three times). Mean > median > mode hints at a slight right skew.

2. **Compute:** (a) the median of 3, 5, 8, 20; (b) the modes of 10, 10, 11, 12, 13, 13.

> [!success]- Answer
> (a) four values, so average the middle two: $(5 + 8)/2 = 6.5$. (b) Both 10 and 13 appear twice: two modes (bimodal).

3. **Check with a number:** data 3, 5, 6, 8, 9. Replace the 9 by 90. What happens to the mean and the median, and which one is the "balance point"?

> [!success]- Answer
> The mean goes from 6.2 to 22.4; the median stays 6. The mean is the balance point: it must move when a value moves far out. The median only counts ranks.

4. **Apply:** revenue goes 100 → 150 → 150. What is the average yearly growth rate, and why is the ordinary mean of the two growth rates (25%) wrong?

> [!success]- Answer
> Geometric: $\sqrt[2]{150/100} - 1 = \sqrt{1.5} - 1 = 22.5\%$. Check: $100 \times 1.2247^2 = 150$. With 25%, $100 \times 1.25^2 = 156.25 \neq 150$. Growth compounds by multiplication, so use the geometric mean of the ratios.

5. **Compute:** sample variance and standard deviation of 5, 7, 9, one column at a time.

> [!success]- Answer
> Mean 7. Deviations −2, 0, 2. Squares 4, 0, 4, sum 8. Variance $8/(3 - 1) = 4$. Standard deviation $\sqrt{4} = 2$.

6. **Explain why:** dataset A has mean 50 and $s = 10$; dataset B has mean 200 and $s = 30$. Which has the larger spread **relative to its size**?

> [!success]- Answer
> $CV_A = 10/50 = 20\%$, $CV_B = 30/200 = 15\%$. A is relatively more spread out, although B's standard deviation is larger. The CV removes units and scale.

7. **Apply:** 80 students, scores roughly Gaussian with mean 70 and $s = 5$. (a) What interval holds about 95%? (b) How many students are in it, and how many outside? (c) What does Chebyshev guarantee for the same interval, with no Gaussian assumption?

> [!success]- Answer
> (a) $70 \pm 2(5)$ = 60 to 80. (b) $0.9544 \times 80 \approx 76$ inside, 4 outside (about 2 each side). (c) at least $1 - 1/2^2 = 75\%$, i.e. at least 60 students.

8. **Check with a number:** a score of 85 when the mean is 70 and $s = 5$. Give its standardised value and say whether the 3-standard-deviation rule flags it.

> [!success]- Answer
> $z = (85 - 70)/5 = 3$. It sits exactly 3 standard deviations from the mean, on the boundary of the lecturer's outlier rule (more than 3). Investigate it.

9. **Compute:** for 1, 3, 5, 7, 9, 11, 13, 15 find $Q_1$, the median, $Q_3$, IQR and both inner fences. Is a new value 30 an outlier? An extreme one? Compare the midhinge with the median.

> [!success]- Answer
> Median 8; lower half 1, 3, 5, 7 gives $Q_1 = 4$; upper half 9, 11, 13, 15 gives $Q_3 = 12$; $IQR = 8$. Inner fences $4 - 12 = -8$ and $12 + 12 = 24$; outer $4 - 24 = -20$ and $12 + 24 = 36$. 30 is above 24 (an outlier) but below 36 (not extreme). Midhinge $(4 + 12)/2 = 8$ equals the median, so symmetric.

10. **Apply:** you want the 95th percentile of 73 sorted values. Which two values do you use and how? If $x_{69} = 40$ and $x_{70} = 44$, what is it?

> [!success]- Answer
> $0.95 \times 73 = 69.35$, so between the 69th and 70th values, 0.35 of the way up: $40 + 0.35(44 - 40) = 41.4$.

11. **Compute and interpret:** pairs $(1,1), (2,3), (3,2), (4,4)$. Find $r$ and say what it means.

> [!success]- Answer
> Means 2.5 and 2.5. Products of deviations sum to $2.25 - 0.25 - 0.25 + 2.25 = 4$. Each variable's squared deviations sum to 5. $r = 4/\sqrt{5 \times 5} = 0.8$: a fairly strong positive linear relationship.

12. **Exam-style:** the weights for a course are 0.5 (coursework), 0.3 (midterm), 0.2 (exam) and the marks are 60, 70, 90. (a) Weighted mean? (b) Why can't the weights 0.5, 0.3, 0.3 be used?

> [!success]- Answer
> (a) $0.5(60) + 0.3(70) + 0.2(90) = 30 + 21 + 18 = 69$. (b) They sum to 1.1, not 1. The weights must add up to 1, otherwise the result is scaled wrongly.

## Next

This finishes the week-6 recordings. Next in the course (per the lecturer): probability, conditional probability and Bayes' theorem (week 7). The recordings for it are not in the project yet. Lesson plan for this week's material: [[22 Statistics teaching prep]].
