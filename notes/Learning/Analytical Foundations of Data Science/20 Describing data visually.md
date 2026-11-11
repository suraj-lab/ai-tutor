---
topic: Analytical Foundations of Data Science (BUCI091H7), Week 6 Statistics 1.2, plotting data
lecture: "lectures/BUCI091H7/Stats 1.2_default.txt"
status: notes written, not yet taught or practised
---
# Describing data visually

**The question:** you have a column of numbers. How do you *see* where the middle is, how spread out it is, and what shape it has, before calculating anything?
**The answer:** put it in a picture that matches its type: a stem-and-leaf or dot plot for a small set, a histogram for anything bigger (count values into equal-width bins), a scatter plot for two variables. Then read three things: centre, spread, shape.

> [!tip] The one idea
> **A histogram is a count table drawn as bars.** Pick equal-width bins that do not overlap, count how many values fall in each, and check the counts add up to $n$. Different bins give a different picture, so the picture is a judgement, not a fact.

Video length 32:13. Timestamps are `hh:mm:ss` in `Stats 1.2_default.txt`. Slide numbers (3-26, 3-35 …) were read from video frames. Follows [[19 Statistics and types of data]]; next is [[21 Numerical summaries]].

> [!note] Not from the lecture
> Every table and count here was recomputed in Python from the 44 values on slide 3-26. The extra bin-shift demonstration in Part 4 and the practice questions are mine.

## The running example: 44 price-to-earnings ratios (slide 3-26)

A price-to-earnings (P/E) ratio compares a company's share price to its earnings per share; the lecturer says to look in the textbook. All 44 values, sorted:

| | | | | | | | | | | |
|---|---|---|---|---|---|---|---|---|---|---|
| 7 | 9 | 10 | 10 | 10 | 10 | 11 | 11 | 11 | 12 | 13 |
| 13 | 13 | 14 | 14 | 15 | 16 | 16 | 16 | 16 | 17 | 17 |
| 18 | 18 | 19 | 19 | 20 | 20 | 21 | 21 | 22 | 23 | 24 |
| 26 | 26 | 27 | 28 | 31 | 37 | 37 | 38 | 42 | 50 | 59 |

Smallest 7, largest 59, $n = 44$.

## Part 1 — Why plot, and what to look for (00:00:20–00:01:37)

You can look at data numerically (compute statistics, note 21) or visually ("by looking by eye … a very quick and easy way to identify any issues and also identify any properties"). With several columns, start by looking at each column on its own (**univariate**) and ask:

- Is there a middle value?
- How much **dispersion** (spread) is there?
- What is the general **shape**?

And check the data type first, because "we have to use the right type of plot for that" (a categorical column needs a different plot from an integer column).

## Part 2 — Stem-and-leaf plot (00:01:37–00:04:20)

Use for **small** sets of whole numbers. Take the leading digit(s) as the **stem** (the row) and the last digit as the **leaf**; put every value with the same stem on the same row. The lecturer treats 7 as `07`.

```text
0 | 7 9
1 | 0 0 0 0 1 1 1 2 3 3 3 4 4 5 6 6 6 6 7 7 8 8 9 9
2 | 0 0 1 1 2 3 4 6 6 7 8
3 | 1 7 7 8
4 | 2
5 | 0 9
```

The row with stem 1 has 24 leaves (ten to nineteen), row 3 has 31, 37, 37, 38 ("as we said here for three, there's 31, 37, another 37 and a 38"). Read it sideways: most values sit in the tens, there is a tail towards 59. "You can very quickly see … a central tendency, a grouping, and how it's dispersed around that." It does not even need the data sorted first.

**Worked example (small set, mine):** 23, 31, 25, 47, 31, 28, 25, 9 →

```text
0 | 9
1 |
2 | 3 5 5 8
3 | 1 1
4 | 7
```

An empty row (stem 1) is kept: it shows a gap in the data.

## Part 3 — Dot plot (00:04:20–00:06:45)

Draw a number line over the range (here 7 to 59) and put a dot above each value. Equal values stack: "four tens, three elevens". The lecturer says he never uses them but the course text does.

**It fails when values do not repeat.** "If it's continuous data where every value is unique, it'd be completely flat and useless to look at." So: small, discrete, repeated values only.

**Check with the data:** the P/E set has 10 four times, 11 three times, 16 four times. Those are the tall towers.

## Part 4 — Frequency distribution and histogram (00:06:45–00:15:00)

This is the generic method. The procedure (slides 3-33 to 3-38):

| Step | What you do | P/E example |
|---|---|---|
| 1 | Sort and find min and max | min 7, max 59 |
| 2 | Choose the number of **bins** $k$ | $k = 6$ (Sturges, below) |
| 3 | Bin width $\approx \dfrac{x_{max} - x_{min}}{k}$, then round to a "nice" number | $\dfrac{59 - 7}{6} = \dfrac{52}{6} = 8.67 \to$ **10** |
| 4 | Set limits | 0, 10, 20, 30, 40, 50, 60 |
| 5 | Count each bin and tabulate | table below |

### The boundary rule

> "between 20, including 20, and less than 30 … we don't want to have the value 30 in both bins and end up with double counting." (00:07:49)

Every bin includes its lower limit and excludes its upper one, written $20 \le x < 30$. Bins must be **disjoint** (no overlap) and of **equal width**. Some packages put the boundary on the other side; "as long as it's done sensibly … there's no double counting."

### The table (slide 3-38)

| Bin ($\text{lower} \le x < \text{upper}$) | Frequency $f$ | Relative $f/n$ | Percent | Cumulative frequency | Cumulative percent |
|---|---|---|---|---|---|
| 0 ≤ x < 10 | 2 | 2/44 = 0.0455 | 4.55 | 2 | 4.55 |
| 10 ≤ x < 20 | 24 | 24/44 = 0.5455 | 54.55 | 26 | 59.09 |
| 20 ≤ x < 30 | 11 | 11/44 = 0.2500 | 25.00 | 37 | 84.09 |
| 30 ≤ x < 40 | 4 | 4/44 = 0.0909 | 9.09 | 41 | 93.18 |
| 40 ≤ x < 50 | 1 | 1/44 = 0.0227 | 2.27 | 42 | 95.45 |
| 50 ≤ x < 60 | 2 | 2/44 = 0.0455 | 4.55 | 44 | 100.00 |
| **Total** | **44** | | **100.00** | | |

- **Sum check:** "add them all up … should add up to the number of data points you've got. If you haven't got the right number, then your range is not correct. You've missed out a chunk of your data." Here $2 + 24 + 11 + 4 + 1 + 2 = 44$ ✓.
- **Relative frequency** = $f / n$ lets you compare two datasets of different sizes. It always sums to 1 (multiply by 100 for percent).
- **Cumulative** = running total of the frequencies. "A non-decreasing value. It can potentially stay the same, but it can't go down." It must end at $n$ (or 100%). Transcript detail: the lecturer's spoken running total is garbled; I used the slide's 2, 26, 37, 41, 42, 44.

```mermaid
xychart-beta
    title "P/E ratios, 6 bins of width 10"
    x-axis ["0-10", "10-20", "20-30", "30-40", "40-50", "50-60"]
    y-axis "Frequency" 0 --> 25
    bar [2, 24, 11, 4, 1, 2]
```

### How many bins? Sturges' rule (00:09:20–00:10:04)

"Every time we double the sample size, we should add one bin."

| Sample size $n$ | 16 | 32 | 64 | 128 | 256 | 512 | 1,024 | 2,048 |
|---|---|---|---|---|---|---|---|---|
| Bins $k$ | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |

The lecturer: "that's the suggested size, it doesn't mean you have to use that". With fewer than about 16 values, a histogram is not worth building.

> [!note] Not from the lecture
> The slide's pattern is $k = 1 + \log_2 n$ ($1 + \log_2 16 = 5$; $1 + \log_2 2048 = 12$). For the 44 P/E values: $1 + \log_2 44 = 6.46$, which the lecture rounds to 6.

### Bin choice changes the picture

The lecturer's warning: "different binning will give you different results. And if you slightly shift the bin starting point, it will also give you a slightly different result." Slide 3-39 shows 6, 8 and 9 bins of the same data: with 6 bins one tall bar near 10-20; with 9 you see a second small hump and the tail.

**Worked example (my recount of the P/E data):**

| Bin scheme | Counts, left to right |
|---|---|
| $[0,10), [10,20), \dots$ (the lecture's) | 2, 24, 11, 4, 1, 2 |
| Boundary on the other side, $(0,10], (10,20], \dots$ | 6, 22, 9, 4, 2, 1 |
| Same width 10, but starting at 5: $[5,15), [15,25), \dots$ | 15, 18, 5, 4, 1, 1 |

All three sum to 44 and all three are "correct", but the first bar is 2, 6 or 15. The four tens sit exactly on a boundary, so the boundary rule moves them.

## Part 5 — Shape: skew, modes, outliers (00:14:51–00:18:10)

Slide 3-42 shows prototype shapes:

```mermaid
flowchart LR
    subgraph row1["Single peak"]
      A["Skewed left<br/>long tail on the LEFT"]
      B["Symmetric<br/>tails equal"]
      C["Skewed right<br/>long tail on the RIGHT"]
    end
    subgraph row2["More than one peak"]
      D["Bimodal: two peaks<br/>(can also be skewed)"]
      E["Multimodal: more than two"]
    end
```

> "People often get this wrong about the concept of skew. At least how it's defined statistically, skew is all about the **tail**, the so-called tail at this end here." (00:15:02)

So "skewed right" means the **long tail points right**, even though the *body* of the data is bunched on the left. The P/E histogram is skewed right (most values 10-30, a tail out to 59).

- **Modes:** "bimodal" if two clear peaks (a "clear structure to it", not noise), "multimodal" if more than two. A peak is the most common value or bin.
- **Outliers:** "data points that don't seem to fit with the rest of the distribution." Look into them: they may be mis-keyed values, a value in the wrong field, a measurement error, or produced by "some other phenomena". Decide *whether to keep them*; they can strongly affect later analysis.

**Advice for your own histograms (00:17:25):** Sturges' rule is only a guide; try several binnings; make bin limits multiples of the bin width; and for **skewed data use more bins**, otherwise the tail is "plopped into one big chunk so you won't be able to see it."

## Part 6 — Frequency polygon and ogive (00:18:11–00:20:10)

| Plot | How | Why use it |
|---|---|---|
| **Frequency polygon** | Put a point at each bin's position at height $f$, add a zero point at each end ($n$ bins give $n + 2$ points), join with lines | You can overlay several on one graph (stacked histograms cannot be overlaid readably) |
| **Ogive** ("O-jive") | Same idea with the **cumulative** frequency (or %) | Always non-decreasing; ends at $n$ or 100% |

> [!note] Not from the lecture
> "Position of each bin" I read as the bin midpoint. For the P/E bins that is 5, 15, 25, 35, 45, 55, plus zero-height points at −5 and 65, so 8 points in all.

The lecturer personally does not use either. The ogive's cumulative idea comes back in week 8.

## Part 7 — Line graphs, log scales, bar charts, pie charts (00:20:10–00:24:15)

- **Line graph:** time on the x-axis. Excel's insert menu makes it. Label everything: title, legend saying which line is which, axis labels, units. Avoid two lines on two different scales: "generally slightly confusing."
- **Logarithmic scale:** on an ordinary axis each tick adds a fixed amount (for example +500). On a log axis each tick **multiplies**: 10, 100, 1,000, 10,000. Use it for compounding data "increasing with some sort of multiplicative aspect"; the curve becomes a straight line.

  **Check with numbers:** 100, 200, 400, 800 (doubling each step) has $\log_{10}$ values 2.000, 2.301, 2.602, 2.903. Equal steps of 0.301 each, so it plots as a straight line.
- **Bar charts:** put the actual values above the bars; otherwise "if that is 24 or so, try to find out, very difficult."
- **Pie charts:** he does not like them. "Can't read them very well", 3D versions are worse, always print the values, and comparing slice sizes by eye (is this three times that?) "is not obvious at all." Designed "for people who just want to look flashy".
- **Tables:** very information dense; fine for summaries.

## Part 8 — Scatter plots (00:24:15–00:26:50)

A **scatter plot** shows bivariate data: each observation is one dot at (x value, y value). Slide 3-56: life expectancy (x) against birth rate (y) for 153 nations. As life expectancy rises, birth rate falls, so the cloud slopes downward: a **negative** association.

> "You can't make any causal link between that. It's just what it is." (00:25:02)

The slide adds that a third variable (for example GDP per capita) could be behind both.

Slide 3-57, six standard patterns:

| Pattern | What the cloud looks like | What knowing $x$ tells you about $y$ |
|---|---|---|
| Strong positive | tight band, rising | $y$ is confined to a narrow range |
| Weak positive | wide band, rising | a lot of spread remains |
| Strong negative | tight band, falling | narrow range |
| Weak negative | wide band, falling | a lot of spread remains |
| No pattern | round blob | nothing |
| Nonlinear | grouped but curved | depends: a straight-line measure "may fail" |

"It doesn't have to be 45 degrees to be positive." Strong versus weak is about how tight the band is. Why the nonlinear case matters: a standard correlation can come out small ("weak") "but there's actually something very real going on and you don't want to miss that." Plot first. Numbers in note 21, Part 14.

## Part 9 — Deceptive graphs (00:27:03–00:32:10)

"Once you see these things, you can't unsee them." Slide 3-61 onwards:

| Trick | What happens | The fix |
|---|---|---|
| **Non-zero origin** | Bars start at 2.1 instead of 0, so the 2015 bar looks half of 2017's: "it looks like the number of length of calls has doubled." | Start bars at zero; the earlier ratio-data rule (note 19): "if you don't start at zero, you can't do any multiplication or divisions." |
| **Squashing or stretching an axis** | Changes the apparent slope | Be consistent across all your graphs |
| **Chopped y-axis on a "soaring" line** | Medical school applications start at 30,000: looks like a surge | Show the true scale: "you wouldn't call that soaring" |
| **3D plots, decoration** | Can't read the values | "Genuine actionable information" only |
| **No source, vague units** | Cannot reproduce or trust it | Cite the source; "good units on the graph" |
| **Too much on the graph** | "Too hard to unpick what's going on" | One clear message |
| **Colour as special effect** | Colour-blind readers; hard to tell categories | "Look at what your image looks like in greyscale" |
| **Mixing forecast with real data** | Reader thinks a guess is a fact | Mark inferred or forecast values as different |
| **Area trick** | Bars/pictures get wider *and* taller, so the area overstates the growth | Keep bar widths equal; "we look at area more than we look at the height" |

**Worked example of the zero-origin trick (my numbers, same shape as slide 3-61):** two bars, 2.4 and 3.0 minutes, axis starting at 2.1.

| | Bar height drawn (value − 2.1) | Ratio of the bars as seen | True ratio |
|---|---|---|---|
| 2.4 min | 0.3 | | |
| 3.0 min | 0.9 | $0.9 / 0.3 = 3.0$ looks like **3 times** | $3.0 / 2.4 = 1.25$, **25% more** |

## Common slips

> [!warning] Common slips
> - **Counting a value on a boundary in two bins** (or in none). Pick one rule: $a \le x < b$.
> - **Frequencies that do not add up to $n$.** You have lost data (bad range) or double-counted.
> - **Reading skew from the body, not the tail.** The body of a right-skewed histogram is on the left.
> - **Too few bins.** With skewed data one bar swallows the tail; try more.
> - **A dot plot for continuous data** with no repeated values, so it comes out flat.
> - **Believing the first histogram.** Shift the start or the width and re-check.
> - **Reading a non-zero-origin bar chart as a ratio.**
> - **Reading a scatter plot as cause and effect.**

## Practice

1. **Stem-and-leaf:** draw it for 23, 31, 25, 47, 31, 28, 25, 9. Use stems 0 to 4.

> [!success]- Answer
> `0 | 9`; `1 |` (empty); `2 | 3 5 5 8`; `3 | 1 1`; `4 | 7`. Leaf = last digit, stem = leading digit; the empty stem 1 shows the gap.

2. **Recall:** which of the following stays flat and useless: a dot plot of (a) test marks out of 10 for 12 students, (b) 12 heights measured to the nearest millimetre?

> [!success]- Answer
> (b). Each height is almost certainly unique, so there are no repeated values to stack. (a) repeats values, so the dots form towers.

3. **Fill the blank (boundary rule):** using $a \le x < b$ with bins starting 0, 10, 20 …, a value of 30 goes in the bin __ ≤ x < __.

> [!success]- Answer
> 30 ≤ x < 40. A bin includes its lower limit and excludes its upper one, so 30 is counted once, in the bin it starts.

4. **Compute:** values run from 3 to 47 and you want 5 bins. What is the raw bin width, what "nice" width would you use, and what are the limits?

> [!success]- Answer
> $(47 - 3)/5 = 8.8$. Round up to 10; limits 0, 10, 20, 30, 40, 50 (covering 3 to 47).

5. **Sturges:** how many bins does the rule suggest for $n = 64$, for $n = 512$, and for $n = 4096$?

> [!success]- Answer
> 7, 10 and 13. Each doubling adds one bin (16 → 5, 32 → 6, 64 → 7 … 512 → 10, 1024 → 11, 2048 → 12, 4096 → 13).

6. **Spot the error:** a histogram table for $n = 20$ has frequencies 3, 9, 5, 2. What is wrong?

> [!success]- Answer
> They add to 19, not 20. One value is missing from every bin (a range that does not cover the data, or a boundary value dropped). Fix the limits or recount.

7. **Compute:** frequencies for five bins are 3, 7, 12, 6, 2. Give the relative frequency of the third bin and the cumulative frequencies and cumulative percent at the third bin.

> [!success]- Answer
> $n = 30$. Relative: $12/30 = 0.40$. Cumulative frequencies 3, 10, 22, 28, 30, so at the third bin 22. Cumulative percent $22/30 = 73.3\%$.

8. **Read the shape:** bar heights left to right are 20, 14, 8, 4, 2, 1. Describe the shape. Then do the same for 3, 9, 4, 2, 5, 10, 3.

> [!success]- Answer
> First: one peak at the left, long tail to the right, so **skewed right**. Second: two separate peaks (9 and 10), so **bimodal**.

9. **Explain why:** your histogram of skewed data hides the tail in one bar. What should you change, and why?

> [!success]- Answer
> Use more bins (narrower width). With few bins the rare large values are lumped into one big chunk and the tail's shape cannot be seen.

10. **Check with numbers:** the P/E data has four values equal to 10. If you switch the boundary rule from $a \le x < b$ to $a < x \le b$, what happens to the first bar's count?

> [!success]- Answer
> The four tens move from the 10-20 bin into the 0-10 bin, so the first bar goes from 2 to 6 (7, 9 and the four tens). The two 20s move too (from 20-30 into 10-20), so the counts become 6, 22, 9, 4, 2, 1. They still sum to 44.

11. **Explain why (log scale):** why would you plot revenue that doubles every year on a log axis?

> [!success]- Answer
> Doubling is multiplication; each equal step on a log axis is a multiplication, so the curve plots as a straight line (100, 200, 400, 800 have $\log_{10}$ 2.000, 2.301, 2.602, 2.903, equal steps).

12. **Exam-style:** a bar chart's axis starts at 2.1. The bars read 2.4 and 3.0. How many times taller does the second bar look, and what is the true ratio? What is the rule being broken?

> [!success]- Answer
> It looks $0.9/0.3 = 3$ times taller; the true ratio is $3.0/2.4 = 1.25$. Bars (ratio data) must start at zero, otherwise heights cannot be compared by multiplication or division.

## Next

[[21 Numerical summaries]]: the mean, median, mode and their relatives, then spread (variance, standard deviation, quartiles, box plots), correlation and skewness. Lesson plan: [[22 Statistics teaching prep]].
