---
topic: Analytical Foundations of Data Science (BUCI091H7), Week 6 Statistics lesson sequence
lecture: "lectures/BUCI091H7/Stats 1.{1,2,3}_default.txt"
status: prepared, diagnostic and lessons not started
---
# Statistics, week 6: eight lessons

**The question:** how do you look at a column of numbers and say, with a picture and a few numbers, what it is made of, where its middle is, how spread out it is, and whether it is lopsided?
**The answer:** build it in order. What a dataset is, what each column allows, how to count it into a histogram, how to read the shape, then the centre, the spread, the quartiles, and two columns together. Every formula is a plain question about the data written down once.

> [!tip] The one idea
> **Every summary answers a question you can ask in plain words.** The mean: "where does it balance?" The median: "what is the middle one?" The standard deviation: "on average, how far is a value from the middle?" The quartiles: "where are the quarter marks?" The formulas are just those questions with numbers in them.

This is **prepared lesson material**, not a report of lessons delivered. No progress record has been changed. All prompts and checks are newly written; the topics and source times come from the recordings. It follows the learner's rules in `config/learning-philosophy.md`: plain words first, one operation per message, real numbers, "check with a number".

Source notes: [[19 Statistics and types of data]] (Stats 1.1), [[20 Describing data visually]] (Stats 1.2), [[21 Numerical summaries]] (Stats 1.3).

## Part 1 — Route and how to use it

```mermaid
flowchart TD
    P["Probe: sums, squares, percentages, sorting"] --> L1["1: Rows, columns, kinds of data"]
    L1 --> L2["2: What can you do with the number? (levels)"]
    L2 --> L3["3: Build a histogram by hand"]
    L3 --> L4["4: Reading shapes, scatter plots, honest axes"]
    L3 --> L5["5: The centre: mean, median, mode"]
    L5 --> L6["6: The spread: variance to standard deviation"]
    L6 --> L7["7: Quartiles, box plots, outliers"]
    L4 --> L8["8: Two columns, weights, shape numbers"]
    L7 --> L8
    L8 --> CAP["Capstone: describe the 33 car brands"]
```

**Tutor rules for the session:**

- Start with the probe; propose this route and wait for the learner to approve or choose a lesson.
- One prediction or one graded question per message. Repeat the current numbers in the chat each time (don't make the learner scroll).
- **Practise first, then check:** never show an answer before an attempt.
- Any problem with several steps goes in a **worksheet** (`Worksheet <topic>.md`, problem pinned at the top, `?` cells), linked with `link_md`. Suggested worksheets: *histogram of P/E ratios*, *variance and standard deviation*, *quartiles and fences*, *correlation of four points*.
- A table, column by column, for every calculation ("Row A − …" style compact notation is out).
- "I'm not sure" → change the format (a table, a number check, a picture). Confused twice in a row → offer to pause and save where we stopped.
- **Source rule:** the recordings are the source. Anything the lecture doesn't say is labelled "not from the lecture". Don't say "not covered", say "not in the recordings I have" (live lectures are not in the transcripts).

For self-study, read one small section of the matching note, try its practice question, then reveal the answer.

## Part 2 — Diagnostic, before teaching

Ask these one at a time and record the reasoning. Don't assume earlier mathematics notes were mastered because they exist: the logs show weak spots with signs and with chaining steps.

| Prompt | What it checks | If it is shaky |
|---|---|---|
| What is $\sum_{i=1}^{3} x_i$ if $x_1 = 4$, $x_2 = 5$, $x_3 = 9$? Say it in words. | The summation sign used in every formula | Lesson 5 opening, in words ("add up all the $x$ values") |
| What is $(-3)^2$, and why is it not $-9$? | Squaring a negative (variance) | Lesson 6, signs |
| What is $\sqrt{16}$, and what is the question "$\sqrt{16}$" asks? | Undoing a square (standard deviation) | Lesson 6 |
| What is 11 out of 44 as a fraction and as a percent? | Relative frequency | Lesson 3 |
| Sort 7, 3, 9, 3 into order and say which is the middle. With four numbers, what do you do? | Median, ties | Lesson 5 |
| Is "twice as hot" the same as 20 °C going to 40 °C? "I'm not sure" is a fine answer. | Starting model of measurement | Lesson 2; don't demand it first |
| In "dot product" (note 01), what happened when two vectors pointed the same way? | Product of pairs, sign of the sum, ready for covariance | Lesson 8 |

> [!success]- Diagnostic reference — reveal after an attempt
> 18 (add them up); 9, because a negative times a negative is positive; 4, "what number times itself gives 16?"; $11/44 = 1/4 = 25\%$; 3, 3, 7, 9, with four numbers the middle is between the 2nd and 3rd, $(3 + 7)/2 = 5$; no, 20 °C is 68 °F and 40 °C is 104 °F, not double; the products are positive, so the sum is large and positive (this is the idea behind covariance).

## Part 3 — Lesson 1: rows, columns and kinds of data

**Source:** Stats 1.1, 00:00:29–00:12:02. **Read:** [[19 Statistics and types of data]], Parts 1–5.

**Goal:** tell an observation from a variable, name univariate/bivariate/multivariate, and say whether a dataset is descriptive or being used to infer.

**Prediction, before explanation:** "Eight out of ten cats prefer a new food. Does that tell you what all cats in the UK prefer?" (Wait for the answer; the point is the leap.)

Teach as separate steps:

1. The cats: the true statement about ten cats versus the claim about all cats. Name them descriptive and inferential. *Why it matters:* the rest of the course is about how big that leap is.
2. Table 2.1 on slide 2-8: one row is one person (an observation), one column is one fact (a variable). Count them together, ignoring the `Obs` column. 8 and 6.
3. One variable is univariate, two bivariate, more than two multivariate. Give them age, then age and salary.
4. Numeric versus categorical, discrete versus continuous. Classify the six columns, one per message.
5. Time series versus cross-sectional with the bankruptcy plots, and why a share's closing price is not a time series.

**Transfer check:** a dataset holds 200 customers with the columns name, age, spend, city, member (yes/no). What is it?

- A. 200 observations, 5 variables, multivariate
- B. 5 observations, 200 variables, multivariate
- C. 200 observations, 5 variables, bivariate
- D. 1,000 observations, 1 variable, univariate

> [!success]- Tutor reference
> A. B swaps rows and columns; C ignores that more than two variables is multivariate; D multiplies the numbers (200 × 5) as though every cell were an observation. If wrong, ask: "what does one row describe?"

**Exit evidence:** counts rows and columns on a new table, and puts one item in each of descriptive, inferential. Use note 19 practice 1–3, one at a time.

## Part 4 — Lesson 2: what can you do with the number?

**Source:** Stats 1.1, 00:12:02–00:21:13. **Read:** note 19, Parts 6–7.

**Goal:** decide a column's level (nominal, ordinal, interval, ratio) with the three questions, and say what arithmetic that level allows.

**Prediction:** "A column holds 1 = Apple, 2 = Samsung, 3 = Dell. The mean is 2.4. What does 2.4 tell you?" (Expected: nothing; use that to open the idea that numbers can be labels.)

Teach as separate steps:

1. Nominal: labels, only count them (and the most common one, the mode).
2. Ordinal: a real order, but no equal gaps. Use Moody's AAA, AA, A: "does AA minus A equal AAA minus AA?"
3. Interval: gaps meaningful, so differences are fine, but zero is arbitrary. **Number check** (the learner's rule): 20 °C → 40 °C, then convert to °F and see 68 → 104, not double.
4. Ratio: zero means none, so ratios are fine. The book on the scale: a scale reading 100 g too high turns a 1:2 ratio (300:600) into 400:700.
5. Put it all on the slide 2-15 flowchart. Asked in order: order? gaps? zero? Likert scales: look ordinal, treated as interval.

**Transfer check:** what is a safe thing to compute from a column of exam grades A, B, C, D, E?

- A. The mean grade
- B. The most common grade
- C. The gap between grade B and grade D
- D. The standard deviation of the grades

> [!success]- Tutor reference
> B. Grades are ordinal: counting works, the mode works. A, C and D all need equal gaps. If wrong: "is B-to-C the same size step as D-to-E?"

**Exit evidence:** classifies a new column by asking the three questions in order. Use note 19 practice 4, 5 and 7.

## Part 5 — Lesson 3: build a histogram by hand

**Source:** Stats 1.2, 00:06:45–00:15:00. **Read:** [[20 Describing data visually]], Part 4. **Worksheet:** *Histogram of P/E ratios*.

**Goal:** from a list of numbers, choose the bin width, set limits, count each bin, and check the total.

**Prediction:** "44 numbers between 7 and 59. You want about six groups of equal width. What width?" (Expected: 52 ÷ 6 ≈ 8.67; then "which friendlier number?")

Teach as separate steps (each is its own message):

1. Sort, and find the smallest and largest. Subtract: that is the range, 52.
2. Divide the range by the number of bins (6): 8.67. Why round: bins like 0, 10, 20 are easier to read than 7, 15.67 …
3. Write the limits: 0, 10, 20, 30, 40, 50, 60.
4. The boundary rule, with a real number: "where does 20 go, in 10–20 or 20–30?" Settle on $\text{lower} \le x < \text{upper}$.
5. Count, **one bin per message**. Then add the six counts. **Say it is a check:** it repeats nothing, it only catches lost values.
6. Relative frequency ($f/44$) and cumulative (a running total). Why each: compare datasets of different sizes; see how many are below a cut-off.
7. Sturges' rule as a guide, and the bin-shift demo (note 20, Part 4): the first bar is 2, 6 or 15 depending on the bin rule.

**Transfer check:** bins are 20–30 and 30–40 (lower included, upper excluded). Where does the value 30 go?

- A. In both bins
- B. In 20–30
- C. In 30–40
- D. In neither

> [!success]- Tutor reference
> C. The lower limit is included. If A, the learner has not met the double-counting problem: ask them to add the bars and compare with $n$.

**Exit evidence:** a correct count table with a total equal to $n$, and one explanation of why two valid histograms can differ. Use note 20 practice 3, 4 and 6.

## Part 6 — Lesson 4: reading shapes, scatter plots and honest axes

**Source:** Stats 1.2, 00:14:51–00:32:10 (skip Parts 2–3, the stem and dot plots, unless time allows). **Read:** note 20, Parts 5–9.

**Goal:** name the shape (skew, modes, outliers), read a scatter plot, and spot a misleading axis.

**Prediction:** "A histogram has most of its bars on the left, then a long thin line of bars stretching right. Is it skewed left or right?" (The trap is body versus tail.)

Teach as separate steps:

1. Skew is about the **tail**. Symmetric, skewed left, skewed right. Bimodal and multimodal for peaks.
2. Outliers: a value that does not fit. The lecturer's list of reasons: mis-keyed, wrong field, other process. Investigate, then decide.
3. Scatter plot: each row of the table is one dot. Strong/weak, positive/negative, no pattern, curved.
4. Honest axes: **numbers check** with bars 2.4 and 3.0 on an axis starting at 2.1 (the first bar's height is 0.3 and the second's 0.9, so it looks three times as tall; the real ratio is 1.25).
5. The other tricks, in one message each, only as the learner needs them: area trick, colour, forecasts, pie charts.

**Transfer check:** most bars are on the left, with a long thin tail on the right. Which shape?

- A. Skewed left
- B. Skewed right
- C. Symmetric
- D. Bimodal

> [!success]- Tutor reference
> B. The tail points right. A is the body-not-tail slip: ask "where does the long thin part point?"

**Exit evidence:** names a shape from bar heights, and says why a non-zero bar chart is misleading using a number. Use note 20 practice 8 and 12.

## Part 7 — Lesson 5: the centre, mean, median, mode

**Source:** Stats 1.3, 00:00:03–00:12:05. **Read:** [[21 Numerical summaries]], Parts 1–6.

**Goal:** compute the three centres, explain why the mean moves with outliers and the median does not, and link the three to skew.

**Prediction:** "Five salaries (thousands): 30, 32, 35, 38, 400. What single number would you quote as 'typical'?" (Don't say which; the learner's choice sets up the lesson.)

Teach as separate steps:

1. **The balance picture** (the learner already thinks in physics): dots on a bar, the mean is where it balances. Move the 400 further out and it tips.
2. Compute the mean: add the five, then divide. 535 ÷ 5 = 107. Does 107 describe anybody? Then the median: sort, take the middle, 35.
3. The mode, and when it fails (two modes, none).
4. **Check with a number:** change 400 to 4000. Mean? Median?
5. With a right tail the mean is dragged toward it: mode < median < mean. Check against the cars: 111 < 113 < 114.7.
6. Only if wanted: the geometric mean for growth rates (100 → 150 → 150), midrange, trimmed mean.

**Transfer check:** the five salaries 30, 32, 35, 38, 400. Best single "typical" value?

- A. The mean, 107
- B. The median, 35
- C. The midrange, 215
- D. The mode (no value repeats)

> [!success]- Tutor reference
> B. The 400 drags the mean and midrange far above everybody else; a mode does not exist. If A: "does anybody earn near 107?"

**Exit evidence:** gets the median of an even-sized set, and predicts what a huge value does to each centre. Use note 21 practice 1–3.

## Part 8 — Lesson 6: the spread

**Source:** Stats 1.3, 00:12:05–00:22:05. **Read:** note 21, Parts 7–10. **Worksheet:** *Variance and standard deviation*.

**Goal:** compute variance and standard deviation by hand, say why we square and take the root, and use the 2-standard-deviation rule.

**Prediction:** "Two classes both average 50. One scored 49, 50, 51; the other 10, 50, 90. Same average, so are they the same?" (Expected: no. Then ask for a number that tells them apart.)

Teach as separate steps, in a table, one column per message:

1. The range (largest − smallest), and why it uses only two values.
2. For 5, 7, 9: the mean, 7.
3. The distance of each value from the mean: −2, 0, 2. **Add them: 0.** Why that is a problem ("the lever balances, by definition").
4. Square each distance: 4, 0, 4. Add: 8.
5. Divide by $n - 1 = 2$: variance 4. Say why $n - 1$ is "to do with the fact that we've estimated the mean" (the lecturer's words), and that the learner need not derive it.
6. The root, 2, and why: variance is in squared units; the root returns to the original units.
7. **Then:** the 2-sd rule. "At least 75% within 2 standard deviations, whatever the shape." The 80-student example: about 76 inside.
8. Only if wanted: the CV (compare spread across units), z-scores.

**Transfer check:** sample variance of 5, 7, 9?

- A. 8
- B. 4
- C. 2.67
- D. 2

> [!success]- Tutor reference
> B. A is the sum of squares (forgot to divide). C divides by $n = 3$ instead of $n - 1 = 2$ (8/3). D is the standard deviation. Ask the learner "what did you divide 8 by?"

**Exit evidence:** a full variance table (mean, distances, squares, divide) on new numbers, and one sentence on why the root. Use note 21 practice 5, 6 and 7.

## Part 9 — Lesson 7: quartiles, box plots and outliers

**Source:** Stats 1.3, 00:22:05–00:31:55. **Read:** note 21, Parts 11–13. **Worksheet:** *Quartiles and fences*.

**Goal:** find $Q_1$, the median and $Q_3$ for a small set, build the fences, and decide whether a value is unusual.

**Prediction:** "If you split a sorted list at its middle, what is the middle of the lower half called?" (Expected hesitation; this is the "median of the median".)

Teach as separate steps:

1. Sort 1, 3, 5, 7, 9, 11, 13, 15. The median: between 7 and 9.
2. Lower half, its median: $Q_1 = 4$. Upper half, its median: $Q_3 = 12$.
3. $IQR = Q_3 - Q_1 = 8$: the width of the middle half.
4. Inner fences: $Q_1 - 1.5 \times IQR = -8$ and $Q_3 + 1.5 \times IQR = 24$. Outer fences with 3.0.
5. Test 30: it is above 24 and below 36, so it is an outlier but not an extreme one. **Say what it is for:** a flag to investigate, not a deletion order.
6. Draw the box plot of the same numbers on the worksheet.
7. Percentile interpolation, only if wanted: $0.95 \times 73 = 69.35$.

**Transfer check:** $Q_1 = 20$ and $Q_3 = 30$. What is the upper inner fence?

- A. 45
- B. 60
- C. 35
- D. 50

> [!success]- Tutor reference
> A: $30 + 1.5 \times 10 = 45$. B is the outer fence (3.0 × 10 = 30, then 30 + 30). C and D come from using the wrong multiple. If wrong, ask "what is the IQR?" first.

**Exit evidence:** correct fences on a new set, and the correct verdict on one outlier. Use note 21 practice 9 and 10.

## Part 10 — Lesson 8: two columns, weights and shape

**Source:** Stats 1.3, 00:32:00–00:39:46, with note 20, Part 8 for the scatter plot. **Read:** note 21, Parts 14–16. **Worksheet:** *Correlation of four points*.

**Goal:** compute a correlation by hand, say what it does and does not measure, compute a weighted mean, and tell the sign of skewness.

**Prediction:** "When $x$ is above its average, is $y$ usually above or below its average? What would that say about the two?" (Link to the dot product from note 01, the learner already did).

Teach as separate steps:

1. For each point: how far is $x$ from the mean of $x$, and how far is $y$ from the mean of $y$? Multiply the two. Add the products.
2. Pairs (1, 1), (2, 3), (3, 2), (4, 4): means 2.5 and 2.5. Products 2.25, −0.25, −0.25, 2.25, sum 4.
3. Divide by the two spreads: $4/(\sqrt{5}\sqrt{5}) = 0.8$. *Why divide:* the covariance has odd units; $r$ is always between −1 and 1.
4. **Number check:** $y = x^2$ on $x = -2, \dots, 2$ gives $r = 0$ (the products sum to 0), yet $y$ is completely determined by $x$. So $r$ means *straight-line only*. Link back to the "nonlinear" scatter.
5. Weighted mean: 0.3, 0.2, 0.4, 0.1 with 85, 68, 78, 90 gives 79.3; weights must add to 1. Grouped mean as frequency weights.
6. Skewness: its sign matches the tail. The cubed distance keeps the sign.

**Transfer check:** $x = -2, -1, 0, 1, 2$ and $y = x^2$ (4, 1, 0, 1, 4). The correlation is 0. Does that mean $y$ has no relationship with $x$?

- A. Yes, $r = 0$ means no relationship at all
- B. No, $r = 0$ only says there is no straight-line relationship
- C. Yes, because $y$ is always positive
- D. No, because $r$ must be 1

> [!success]- Tutor reference
> B. A is the usual slip. If A, plot the five points and ask what shape they make.

**Exit evidence:** a worked $r$ on new pairs and one sentence on what $r$ does not tell you. Use note 21 practice 11 and 12.

## Part 11 — Capstone: describe the car data

Use the 33 values on slide 4-70 ([[21 Numerical summaries]]). The learner does one step at a time, in order:

| Step | Question | Result (reference) |
|---|---|---|
| 1 | Is it categorical or numeric? Which level? | numeric, ratio (0 defects is none) |
| 2 | Histogram shape, from a sorted list | right-skewed |
| 3 | Centre: mean, median, mode | 114.70, 113, 111 |
| 4 | Do they agree with the shape? | mode < median < mean: yes, right skew |
| 5 | Spread: range, then $s$ | 87, 18.07 |
| 6 | Quartiles and IQR | 107, 113, 126; 19 |
| 7 | Fences: any outlier? | upper inner fence 154.5, Land Rover 170 is an outlier, not extreme |
| 8 | Same verdict by the standard-deviation rule? | $z = 3.06$, just past 3 sd: yes |
| 9 | Which centre would you quote, and why? | the median, 113, or the trimmed mean; the mean is pulled up by the 170 |

## Part 12 — Weak spots to watch (predicted, not observed)

These are likely slips from the existing logs and the note's slips lists; none has been observed on this topic yet.

- **Signs:** a negative distance, a negative product in covariance.
- **Fractions and division:** dividing by $n - 1$ rather than $n$.
- **Writing answers with labels:** $\bar{x} = \dots$, $s = \dots$, not a bare number.
- **Skew from the body, not the tail.**
- **Treating a number in a column as an amount.**

## Next

Start with the probe (Part 2). After the session, record results in [[00 Progress]], name the worksheet under "Next session", and add any slip that is specific to this topic there, not in the philosophy file.
