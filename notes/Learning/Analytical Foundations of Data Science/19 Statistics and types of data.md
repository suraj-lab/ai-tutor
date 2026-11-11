---
topic: Analytical Foundations of Data Science (BUCI091H7), Week 6 Statistics 1.1, what statistics is, terminology, types of data
lecture: "lectures/BUCI091H7/Stats 1.1_default.txt"
status: notes written, not yet taught or practised
---
# Statistics and types of data

**The question:** before we calculate anything from a dataset, what is a dataset made of, and which calculations does each column allow?
**The answer:** a dataset is rows (observations) and columns (variables). Each column has a type, and the type decides what you may do with its numbers. Ask three things in order: is there a natural order, are the gaps between values meaningful, does zero mean "none of it"?

> [!tip] The one idea
> **A number in a column does not mean you may do arithmetic on it.** "1 = Apple, 2 = Samsung, 3 = Dell" are labels. Adding them is meaningless. Always ask what the column *represents* before choosing a statistic.

Video length 21:15. Timestamps are `hh:mm:ss` in `Stats 1.1_default.txt`. The slides were read from video frames (slide numbers 2-8 and 2-15 below). The next note is [[20 Describing data visually]].

> [!note] Not from the lecture
> The worked checks and the practice questions are mine. Where the audio was garbled I say what I reconstructed.

## Part 1 — What "statistics" means (00:00:29–00:03:10)

Two meanings of the word:

| Meaning | In the lecturer's words | Example |
|---|---|---|
| The discipline | "learning from data effectively and the consequences of that" | the science of collecting, organising, analysing, interpreting, presenting data |
| One measurement | "any form of summary, simply numeric, that is relevant to your dataset" | the mean, the median, the mode — "there could be multiple statistics you'll take" |

**Descriptive versus inferential.** The lecturer's example: feed some cat food to ten cats, eight prefer it.

- **Descriptive:** "eight out of these ten cats like it". A true statement about *those ten cats*. Nothing is guessed.
- **Inferential:** "what about the entire population of cats in the United Kingdom? Would it be eight out of ten?" That is a *leap* from the data to something bigger.

> "how we go from the descriptions, which are true statements about that data, to inferences is a lot about what we do in statistics." (00:03:00)

```mermaid
flowchart LR
    D["10 cats tested<br/>(the data)"] -->|"describe"| T["8 of these 10 prefer it<br/>(a fact)"]
    D -->|"infer (a leap)"| P["maybe about 80% of all UK cats?<br/>(a claim that needs justifying)"]
```

**Why it matters:** this week is all description. Inference (weeks 8-9) is where we find out how big a leap the data justifies.

## Part 2 — The course map (00:03:10–00:04:28)

The course text splits into facts about the data (left of its tree) and generalising from it (right). We will not cover the whole book, only four weeks:

| Week | Topic |
|---|---|
| 6 (this one) | Exploratory data analysis: summarise the data, check it makes sense and is useful |
| 7 | Probability, conditional probability, Bayes' theorem |
| 8 | Probability distributions: discrete versus continuous, estimating them |
| 9 | Hypothesis testing and regression |

## Part 3 — Observations, variables, dimensions (00:04:28–00:07:33)

Slide 2-8 shows Table 2.1:

| Obs | Name | Age | Salary | Position | Veteran? | Education |
|---|---|---|---|---|---|---|
| 1 | Frieda | 45 | 87,100 | Personnel director | No | Master's |
| 2 | Stefan | 32 | 76,500 | Operations analyst | No | Doctorate |
| 3 | Barbara | 55 | 108,200 | Marketing VP | Yes | Master's |
| 4 | Donna | 27 | 79,000 | Statistician | No | Bachelor's |
| 5 | Larry | 46 | 46,000 | Security guard | No | High School |
| 6 | Alicia | 52 | 98,500 | Comptroller | Yes | Master's |
| 7 | Alec | 65 | 125,200 | Chief executive | No | Master's |
| 8 | Jaime | 50 | 71,200 | Public relations | No | Bachelor's |

- **Observation** = one row: "each row corresponds to one record, one data item … This is called an observation." Here 8 observations.
- **Variable** = one column: "Each column then is referred to as a variable … each column has one data type."
- The book's table title says 5 variables. The lecturer says that is a typo: the slide corrects it to **6 variables** (Name, Age, Salary, Position, Veteran?, Education) and the `Obs` column is "just the row number", like an Excel row label, so ignore it.

**Check with a count:** columns left to right after `Obs`: Name 1, Age 2, Salary 3, Position 4, Veteran 5, Education 6. So 6 variables × 8 observations = 48 data cells.

**How many variables are in the dataset?**

| Word | Number of variables | Example from the lecture |
|---|---|---|
| Univariate | 1 | monthly sales |
| Bivariate | 2 | age and salary (to look at "the correlation between the age of a person and amounts they get paid") |
| Multivariate | more than 2 | Table 2.1 |

"We don't say trivariate or any other terminology, just simply univariate, bivariate, multivariate."

## Part 4 — Categorical versus numeric (00:07:39–00:09:00)

```mermaid
flowchart TD
    V["A variable"] --> C["Categorical (qualitative)<br/>no arithmetic, only counting"]
    V --> N["Numeric"]
    N --> D["Discrete: countable, 1, 2, 3, 4"]
    N --> K["Continuous: any value in an interval"]
```

- **Categorical:** "you can't do any simple mathematical operations on it. You can't add a master's degree plus an undergraduate degree." All you can do is count them.
- **Discrete numeric:** countable (number of children). **Continuous numeric:** falls anywhere in a range (a weight). The split matters later for probability distributions (week 8).

**Worked example (from Table 2.1):**

| Variable | Kind |
|---|---|
| Name | categorical |
| Age | numeric, discrete (whole years) |
| Salary | numeric (money, treated as continuous) |
| Position | categorical |
| Veteran? | categorical, yes/no ("effectively boolean") |
| Education | categorical (the lecturer: "discrete things like the degree") |

> [!note] Not from the lecture
> Education has a natural order (High School < Bachelor's < Master's < Doctorate). By the Part 6 rule that makes it *ordinal*, not nominal. The lecture does not classify it further.

## Part 5 — Time series versus cross-sectional (00:09:00–00:12:02)

| Type | Meaning | Example |
|---|---|---|
| **Time series** | the same quantity measured at *regular* intervals: "it needs to be regular with a certain periodicity" | consumer bankruptcies per year, 1995-2018 (a slide: just under a million in 1995, over 2 million around 2005, up and down after) |
| **Cross-sectional** | "everything that occurs at a point in time" | bankruptcies in 2018 split by US state, shown as a **histogram** (how many states had 0-1, 1-2, 2-3 … per thousand people; the most common bin had about 19 states) |

The trap: **a share's closing price is not a time series** as it stands. Markets close Monday-Friday only, so there is "missing data" at weekends. You have to transform it (for example, use weekly data) first.

**Why it matters:** the two types get different plots. Time series go on a line graph with time on the x-axis (note 20, Part 7). Cross-sectional spread is shown with a histogram (note 20, Part 4).

## Part 6 — Levels of measurement (00:12:02–00:19:30)

Being numeric is not enough. Some variables allow more arithmetic than others. The lecturer builds four levels from the weakest to the richest. Slide 2-15 is a flowchart:

```mermaid
flowchart TD
    Q1{"Natural data ordering?"} -->|No| Nom["NOMINAL<br/>only counting<br/>(forms of business for tax)"]
    Q1 -->|Yes| Q2{"Scale distances meaningful?"}
    Q2 -->|No| Ord["ORDINAL<br/>counting and rank order<br/>(Moody's bond ratings)"]
    Q2 -->|Yes| Q3{"Meaningful zero point?"}
    Q3 -->|No| Int["INTERVAL<br/>sums and differences<br/>(Likert scale)"]
    Q3 -->|Yes| Rat["RATIO<br/>any maths operation<br/>(annual dental visits)"]
```

| Level | Order? | Gaps meaningful? | True zero? | Allowed (slide) | Lecture example |
|---|---|---|---|---|---|
| Nominal | no | no | no | counting, frequencies | Apple/Samsung/Dell/HP coded 1/2/3/4 |
| Ordinal | yes | no | no | counting and order statistics | Moody's ratings AAA, AA, A …; frequently/sometimes/rarely/never |
| Interval | yes | yes | no | sums and differences (mean, standard deviation) | temperature in °F or °C |
| Ratio | yes | yes | yes | everything: ratios, logs, mean, standard deviation | weight, annual dental visits (0, 1, 2 …) |

### Nominal (00:12:08–00:14:08)

Code Apple = 1, Samsung = 2, Dell = 3, HP = 4. Then "Apple plus Samsung doesn't equal Dell". The codes "could be interchanged and make no effective difference." So:

- no mean (adding the codes and dividing is nonsense)
- the **mode** still works: "how many times has the value one appeared in your data?" The most frequent code is the most popular brand.

> "even if you have numbers in the column, you need to know what the variable actually represents to know if you can do any of these operations." (00:13:44)

### Ordinal (00:14:08–00:15:46)

There is a real ranking (AAA is better than AA), but "does AA minus A equal AAA minus AA? … that probably doesn't make any sense". Same with the access frequency scale: "frequently, sometimes, rarely, never". "Sometimes minus frequently" is not "rarely minus sometimes". So no subtraction, no addition, no mean.

### Interval (00:15:46–00:17:07)

Order *and* meaningful gaps. Temperature: "70 minus 60 is ten degrees, well, that's the same as 30 minus 20." So you may add and subtract. You may **not** multiply: "doubling the temperature … doesn't kind of make sense".

**Check with a number (my arithmetic, from the lecturer's claim).** Say 30°F "doubles" to 60°F. Convert with $C = (F - 32) \times 5/9$:

| | °F | °C |
|---|---|---|
| before | 30 | $(30-32)\times 5/9 = -1.1$ |
| after "doubling" | 60 | $(60-32)\times 5/9 = 15.6$ |

In °C the number did not double, so "twice as hot" is not a fact about the temperature. It is an accident of where the scale puts its zero.

### Ratio (00:17:07–00:19:30)

Needs the extra condition: **zero must mean "none of the thing"**. Kelvin has that, Celsius and Fahrenheit do not. The lecturer says zero Kelvin is "-20 and 73 degrees centigrade"; that is the transcript garbling −273.15 °C. Not from the lecture: that is the real value.

**The book-weighing example (the transcript garbles two numbers, so these are reconstructed):**

| | Working scale | Scale that reads 100 g too high |
|---|---|---|
| Book 1 | 300 g | 400 g |
| Book 2 | 600 g | 700 g |
| Book 1 ÷ Book 2 | 300 ÷ 600 = **0.5** | 400 ÷ 700 = **0.57** |
| Book 2 − Book 1 | 300 g | 300 g |

> "Differences still work out, but divisions don't." (00:18:53)

The faulty scale has its zero in the wrong place. Differences cancel the 100 g offset, ratios do not. So ratio statements need a true zero.

> [!note] Not from the lecture
> I changed "two grams" in the transcript to 300 g. Only a 300 g book gives "half the weight" of a 600 g book, and 300 + 100 = 400 matches the lecturer's "now weighs 400".

## Part 7 — Likert scales (00:19:35–00:21:13)

"Do you agree or do you not agree?" with 5 to 7 options (strongly disagree … strongly agree). They look ordinal, but:

> "the difference between neither agree and some agree is the same as some agree and strongly agree. That is the assumption people work with, whether it's true or not." (00:20:04)

So they are **treated as interval**. An odd number of options gives a neutral middle (you can code it 0). Some surveys use an even number to force a side: "either improve or worse, they won't give you that option." The slide agrees: Likert is in the interval box.

## Common slips

> [!warning] Common slips
> - **Counting the `Obs` column as a variable.** It is just the row number. 6 variables, not 7.
> - **Taking the mean of codes.** `1, 2, 3, 4` standing for brands, or a 1-5 *category* code, are not amounts.
> - **Saying "numeric" settles it.** Numbers in a column say nothing about whether you may subtract or divide them.
> - **Reading "twice as hot" off °C or °F.** No true zero, so no ratios.
> - **Treating a share's closing price as a time series without checking the gaps** (weekends).
> - **Confusing descriptive with inferential.** "8 of these 10" is a fact; "80% of all cats" is a claim.

## Practice

Eight to twelve questions. Answers are hidden: try first, then click.

1. **Recall:** in Table 2.1, what is an observation, what is a variable, and how many of each are there (after the lecturer's correction)?

> [!success]- Answer
> An observation is one row (one person); a variable is one column (one fact about each person). 8 observations and 6 variables (the `Obs` column is only the row number).

2. **Classify:** call the dataset in each case univariate, bivariate or multivariate: (a) monthly sales only; (b) age and salary; (c) Table 2.1.

> [!success]- Answer
> (a) univariate (1 variable); (b) bivariate (2); (c) multivariate (6, more than two).

3. **Descriptive or inferential?** (a) "8 of the 10 cats I tested preferred brand A." (b) "So about 80% of all UK cats prefer brand A."

> [!success]- Answer
> (a) descriptive, a true statement about the 10 cats. (b) inferential, a generalisation to a population the data did not include.

4. **Predict the check:** a column codes brands 1 = Apple, 2 = Samsung, 3 = Dell, 4 = HP. A colleague reports "the mean brand is 2.4". What is wrong, and which "average" would still be meaningful?

> [!success]- Answer
> The codes are nominal labels, so adding and dividing means nothing (2.4 is not a brand). The **mode** (most frequent code) still works because it only counts.

5. **Classify the level (nominal, ordinal, interval, ratio):** (a) forms of business for tax (sole proprietor, corporation …); (b) Moody's ratings Aaa, Aa, A …; (c) a 1-5 "rate your dorm food" score; (d) annual dental visits.

> [!success]- Answer
> (a) nominal; (b) ordinal; (c) interval, as a Likert scale is *treated* (the lecturer's assumption of equal gaps); (d) ratio, because 0 visits means none, and 4 visits is twice 2 visits. These are the four examples on slide 2-15.

6. **Explain why:** an ordinal variable has an order. Why can we still not subtract two of its values?

> [!success]- Answer
> The gaps between neighbouring values need not be equal: "sometimes minus frequently" is not the same size as "rarely minus sometimes", so a difference has no fixed meaning.

7. **Check with a number:** the temperature rises from 20 °C to 40 °C. Is it "twice as hot"? Convert to °F ($F = C \times 9/5 + 32$) and decide.

> [!success]- Answer
> No. 20 °C = 68 °F and 40 °C = 104 °F; 104 is not 2 × 68 = 136. Celsius and Fahrenheit are interval scales (no true zero), so "twice as hot" has no meaning on either.

8. **Fill the blank:** a scale reads 100 g too high. Book A is 300 g and book B is 600 g. The true ratio is __, the scale's ratio is __.

> [!success]- Answer
> 0.5 and 400 ÷ 700 ≈ 0.57. Differences (300 g) agree, ratios do not, because the faulty scale has no true zero.

9. **Spot the error:** "Annual wages 1995-2018, one value per year, so that is cross-sectional data."

> [!success]- Answer
> It is a **time series**: the same quantity at regular yearly intervals. Cross-sectional data is everything at *one* point in time (for example wages by state in 2018).

10. **Apply:** a share's closing price exists Monday to Friday only. Why is it not a time series as it stands, and what would you do?

> [!success]- Answer
> Time series need observations at regular intervals; weekends are missing. Transform it first (for example use a weekly value), then it is a regular time series.

11. **Order the checks:** you meet a new numeric column. List, in order, the three questions that tell you its level.

> [!success]- Answer
> 1. Is there a natural ordering? (no → nominal) 2. Are the distances between values meaningful? (no → ordinal) 3. Is there a meaningful zero? (no → interval, yes → ratio).

12. **Exam-style:** the survey option "strongly agree" is coded 5 and "strongly disagree" 1. Someone averages the answers. Is that allowed? What assumption are they making?

> [!success]- Answer
> It is common practice: the scale is treated as **interval**, which assumes each step (disagree → neutral → agree) is the same size. Strictly it is ordinal data, so the lecturer says to be aware of the assumption.

## Next

[[20 Describing data visually]]: stem-and-leaf and dot plots, building a histogram by hand from 44 price-to-earnings ratios, skew and outliers, scatter plots, and deceptive graphs. Lesson plan: [[22 Statistics teaching prep]].
